#!/usr/bin/env python3
"""Book I: Dune — Part 2 (Act II-B: Smuggler Web & Harkonnen Shadows + Act III: The Storm Over Arrakeen).

Covers 17 hand-crafted SweepWeave 0.1.9 encounter specifications:
  - spool_b1_act2_intrigue (9): b1_smuggler_sanctuary .. b1_choam_ultimatum
  - spool_b1_act3_climax (8): b1_shield_wall_atomics .. b1_jihad_precipice
"""

from __future__ import annotations

from typing import Any, Dict, List

from schema_dsl import des_linear

BOOK1_PART2_SPECS: List[Dict[str, Any]] = [
    # =========================================================================
    # SPOOL 3: ACT II-B — SMUGGLER WEB & HARKONNEN SHADOWS (9 encounters)
    # =========================================================================
    {
        "id": "b1_smuggler_sanctuary",
        "title": "The Water-Smugglers' Outpost",
        "graph_x": 720,
        "graph_y": 260,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_jessica",
        "ally_npc": "char_guild_tleilax",
        "prose": (
            "\"Deep in the human unconscious is a pervasive need for a logical universe that makes sense. "
            "But the real universe is always one step beyond logic.\" — Princess Irulan, Sayings of Muad'Dib.\n\n"
            "Beneath sun-bleached camouflage netting west of Carthag, smuggler crews unload unmarked "
            "ornithopter wings and black-market stillsuit parts from a hidden rock overhang. Gurney "
            "Halleck's inkvine scar pales in fierce disbelief when he sees you and Jessica alive, though "
            "his hand lingers near his baliset and his kindjal blade—convinced still by Thufir Hawat's "
            "old rumor that Jessica betrayed Duke Leto. Outside, smuggler lookouts scan the sky for "
            "Harkonnen bounty hunters while whispering of Guild bribes and spies inside Giedi Prime."
        ),
        "options": [
            {
                "text": "Trade decoded Atreides garrison maps for water, weapons, and desert guides into the erg.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Staban Tuek weighs the tactical value of your maps and seals the bargain with "
                            "clean catchbasin water, while his courier hands you encrypted Harkonnen arena "
                            "dispatches smuggling news straight out of Giedi Prime."
                        ),
                        "next": "b1_feyd_arena_mirror",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Suspicious smuggler lieutenants demand steep surcharges before releasing desert "
                            "gear; as they stall, a captured courier drops chilling proof that Baron Harkonnen "
                            "holds your father's Mentat alive in chains."
                        ),
                        "next": "b1_hawat_captive",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Inspecting the smuggler manifests reveals why Tuek's crews survive under the Baron's "
                            "nose: Guild Steersmen quietly shield contraband spice runs to hedge against "
                            "Harkonnen incompetence—a mirror of Giedi Prime's rot."
                        ),
                        "next": "b1_feyd_arena_mirror",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Tap the smugglers' covert courier relays to intercept Baron Harkonnen's private dispatches.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your Mentat training slices through the Baron's courier ciphers in an hour, "
                            "exposing Thufir Hawat's desperate captivity on Giedi Prime and the lethal poison "
                            "tethering the old assassin to Vladimir Harkonnen's whim."
                        ),
                        "next": "b1_hawat_captive",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A stray frequency burst nearly triggers a Harkonnen patrol sweep over the ridge; "
                            "forced underground into the contraband vaults, you sift intercepted holo-reels "
                            "featuring the Baron's rising heir Feyd-Rautha."
                        ),
                        "next": "b1_feyd_arena_mirror",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Reading the Baron's own supply traffic reveals how coldly Kaitain abandoned House "
                            "Atreides: Imperial Sardaukar transports already departed under Guild silence, "
                            "leaving Hawat alone inside the enemy keep."
                        ),
                        "next": "b1_hawat_captive",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Face Gurney's knife with plain grief and tell him Yueh's true betrayal without Bene Gesserit tricks.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Gurney drops to one knee with tears cutting tracks through desert grime, swearing "
                            "his blade anew and sharing smuggler rumors that old Thufir Hawat still breathes "
                            "inside the Baron's black fortress."
                        ),
                        "next": "b1_hawat_captive",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Gurney sheaths his steel for your sake, yet his eyes remain cold whenever Jessica "
                            "speaks; bitter silence hangs over the rock camp while couriers bring fresh tales "
                            "of Feyd-Rautha's blood games."
                        ),
                        "next": "b1_feyd_arena_mirror",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Winning Gurney back by naked truth rather than Voice reminds Jessica of Leto's "
                            "finest grace—though you wonder privately how long honesty can survive once the "
                            "Baron's captive Mentat calculates your doom."
                        ),
                        "next": "b1_hawat_captive",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Offer the smuggler captains secret wild-spice shares in exchange for Guild shipping schedules.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Greed unlocks every locked case in the canyon; Tuek hands over complete Heighliner "
                            "timetables alongside Giedi Prime intelligence profiling the Baron's nephew Feyd-Rautha "
                            "as the future governor of Dune."
                        ),
                        "next": "b1_feyd_arena_mirror",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica warns sharply that trading unharvested desert melange offends every Fremen "
                            "taboo, and the smugglers' loose tongues nearly blow your shelter while courier "
                            "packets expose Hawat's grim survival."
                        ),
                        "next": "b1_hawat_captive",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Studying the Guild cargo ledgers reveals a massive dark-market flow moving toward "
                            "Giedi Prime—proof the Baron is quietly stockpiling illegal melange behind Shaddam's "
                            "back for his golden heir."
                        ),
                        "next": "b1_feyd_arena_mirror",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_hawat_captive",
        "title": "The Poisoned Mentat",
        "graph_x": 820,
        "graph_y": 190,
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_harkonnen",
        "ally_npc": "char_jessica",
        "prose": (
            "Across the gulf of space on oil-choked Giedi Prime—and reconstructed line by agonizing line "
            "from smuggler intercepts spread across your cave map—Thufir Hawat drinks his daily residual "
            "antidote from Baron Vladimir Harkonnen's table. Believing you dead in the storm and Jessica "
            "the traitor who doomed Duke Leto, your father's ancient Master of Assassins now feeds the "
            "Baron cold analyses of Arrakis's desert tribes. Yet buried inside Hawat's tactical memos "
            "flickers a subtle Atreides shorthand only a Mentat-trained pupil would recognize as a secret "
            "warning."
        ),
        "options": [
            {
                "text": "Slip Yueh's true imperial-conditioning breach into smuggler channels to free Thufir's tortured conscience.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "The coded proof reaches Giedi Prime beneath spice ballast; Hawat's next projections "
                            "quietly steer Baron Harkonnen into underestimating the southern tribes while Rabban "
                            "squeezes Arrakeen into open revolt."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Harkonnen counter-spies intercept half the message, tightening the guard around "
                            "Hawat while forcing you to rely on Guild satellite bribes to hide your desert "
                            "movements from orbital sweeps."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even while trying to heal Hawat's grief, Jessica admits coldly that the Sisterhood "
                            "knew Suk conditioning could be cracked—exposing deeper Bene Gesserit fingerprints "
                            "across the Missionaria myths guiding Dune."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Exploit the Baron's blind trust in Hawat's data to feed false desert numbers into Harkonnen patrols.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your planted smuggler sightings convince the Baron that only ten thousand wild "
                            "Fremen exist; Rabban's punitive taxes strike blindly at innocent graben villages "
                            "while your desert forces multiply unseen."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Hawat's razor-sharp intuition catches the statistical seam in your bait and "
                            "privately warns the Baron to petition the Spacing Guild for orbital surveillance "
                            "satellites over the southern erg."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Playing chess against your own beloved teacher leaves a metallic taste on your "
                            "lips: victory over Vladimir Harkonnen demands turning even loyalty and grief into "
                            "ammunition."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Forbid Jessica from silencing Hawat's suspicion through Bene Gesserit agents, trusting Atreides honor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.15,
                "reactions": [
                    {
                        "text": (
                            "Jessica yields with quiet pride, laying open instead her old Sisterhood records "
                            "so you can judge for yourself where Bene Gesserit craft ends and honest Atreides "
                            "statecraft begins."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Left unchecked, rumors of Jessica's witchery leak from smuggler camps back to "
                            "Rabban's secret police, sparking savage interrogations across the graben towns "
                            "that beg for Fremen retaliation."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Refusing Sisterhood assassins proves your independence, yet Jessica's pale face "
                            "reminds you that Wallach IX rarely forgives tools that slip out of its hands—"
                            "especially on a planet primed with its scriptures."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Decode Hawat's hidden shorthand to compute the Emperor's true Sardaukar casualties and Guild costs.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Hawat's buried margins confirm a stunning prize: Guild transport tariffs nearly "
                            "bankrupted House Harkonnen during the invasion, making the Steersmen vulnerable "
                            "to a direct spice-bribe squeeze."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The ledger exposes something darker as well—Hawat's own grim computation that "
                            "Arrakis's desert harshness breeds fighters equal to Salusa Secundus, a secret the "
                            "Baron will soon test against the southern tribes."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Buried inside Hawat's footnote lies a single Bene Gesserit citation about "
                            "desert messiah-cults—confirming the old Mentat suspects the Sisterhood seeded "
                            "Arrakis long before House Atreides arrived."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_feyd_arena_mirror",
        "title": "The White Blade of Giedi Prime",
        "graph_x": 820,
        "graph_y": 330,
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_harkonnen",
        "ally_npc": "char_irulan",
        "prose": (
            "Through smuggler holo-dispatches and the piercing glass of spice visions, the triangular "
            "gladiator arena of Giedi Prime flickers alive before you. Seventeen-year-old Feyd-Rautha "
            "Harkonnen circles a half-drugged Atreides captive with sleek, predatory grace, hiding a "
            "poisoned white needle beneath his gilded belt while Baron Vladimir gloats above. Seated in "
            "the Imperial box beside the Baron, Count Hasimir Fenring and Lady Margot watch with sharp "
            "Bene Gesserit calculation—measuring the Harkonnen nephew whom the Sisterhood meant to wed "
            "to an Atreides daughter instead of letting you be born."
        ),
        "options": [
            {
                "text": "Memorize Feyd-Rautha's hip-feints and concealed bladework as a cold rehearsal for the duel ahead.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "You mark the millisecond Feyd shifts weight onto his left heel before unleashing "
                            "the concealed needle—a tell etched permanently into your nerves while couriers "
                            "bring news of Rabban's worsening terror on Arrakis."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Staring too long at your dark cousin triggers a sharp prescient blind spot around "
                            "Count Fenring's box, leaving you uneasy about what orbital spies the Guild might "
                            "sell to Kaitain next."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "In Feyd's cruel, charismatic smile you recognize an unsettling twin—the mirror "
                            "prince you might have become had Jessica obeyed Wallach IX and handed your blood "
                            "to Giedi Prime."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Renounce the Bene Gesserit breeding matrix that treated Atreides and Harkonnen heirs like livestock.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Your fierce repudiation cuts straight to the heart of Lady Margot's mission on "
                            "Giedi Prime; turning back to Jessica, you demand she unveil every hidden "
                            "Missionaria lever the Sisterhood planted on Dune."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica warns that scorning the Sisterhood's grand design will not save Arrakeen's "
                            "townsfolk from Baron Harkonnen's deliberate squeeze—Rabban is already burning "
                            "villages to make Feyd look merciful later."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as you defy the breeding ledger, a quiet irony stings: Wallach IX already "
                            "sent Lady Margot to salvage Feyd's bloodline regardless of who dies beneath the "
                            "sun of Arrakis."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Acknowledge the cold Harkonnen predator coiled inside your own veins and harness its ruthlessness.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Instead of flinching from your grandfather's cruelty, you dissect it like a weapon "
                            "and resolve to out-squeeze the Baron himself—starting with the Spacing Guild's "
                            "secret orbital silence over the south."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica catches the sudden winter in your eyes and steps back in silent dread; "
                            "embracing Giedi Prime's calculus draws you swiftly toward matching Rabban's "
                            "brutality stroke for stroke."
                        ),
                        "next": "b1_rabban_squeeze",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "A subtle ancestral whisper applauds inside your blood—not Duke Leto's noble bass, "
                            "but a silken Harkonnen purr delighted to discover how easily an Atreides can "
                            "justify terror."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Slip a covert diplomatic cipher toward Kaitain's watchers to test cracks in Shaddam's court.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Your veiled Landsraad probe draws an unexpected reply from Imperial observers "
                            "around Princess Irulan: Shaddam fears Baron Harkonnen's ambition almost as much "
                            "as he fears losing Guild favor."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Count Fenring intercepts your relay within days and answers only with a mocking "
                            "blank seal—forcing you to double down on Guild satellite bribes before Imperial "
                            "probes sweep the southern rim."
                        ),
                        "next": "b1_guild_satellite_blackmail",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The Imperial court's subtle counter-signal carries unmistakable Bene Gesserit "
                            "phrasing beneath its polite seal, proving Princess Irulan's tutors already "
                            "track the strange offworld prophet rumored among Arrakis's Missionaria tribes."
                        ),
                        "next": "b1_missionaria_codex",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_guild_satellite_blackmail",
        "title": "No Satellites Over the South",
        "graph_x": 940,
        "graph_y": 140,
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_stilgar",
        "prose": (
            "High above Arrakis's frozen polar sink, Spacing Guild Steersmen suspended in swirling "
            "orange melange gas accept vast untaxed spice bribes from Fremen emissaries to enforce a "
            "total orbital blackout: no weather satellites may cross the southern hemisphere. That "
            "expensive silence hides millions of desert fighters, thriving windtraps, and secret "
            "palmaries from Emperor and Baron alike. Tonight, however, desert lookouts track a rogue "
            "Imperial telemetry pod drifting down toward the southern escarpment while smug Guild "
            "agents demand triple melange tribute to blind its scanning lens before dawn breaks."
        ),
        "options": [
            {
                "text": "Pay the Spacing Guild double in raw desert melange and enforce absolute darkness over the south.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The Steersmen swallow the bribe within an hour and quietly burn the rogue pod out "
                            "of orbit; protected beneath an empty sky, Stilgar leads you down to inspect the "
                            "secret southern catchbasins."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Draining the sietch spice reserves sparks fierce grumbling among northern fighters, "
                            "who insist the desert should pay offworlders in steel rather than tribute—rallying "
                            "around your Fedaykin training ledges."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The Guild's instantaneous obedience exposes their fatal addiction: the masters of "
                            "interstellar space are nothing more than timid parasites whose vision dims the "
                            "moment melange tightens."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Dispatch Fedaykin raiders across the open flats to smash the telemetry pod before it links.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your desert commandos ride a racing Maker straight through the drop zone, "
                            "shattering the Imperial relay into molten sand and returning energized to expand "
                            "their weirding guerrilla war."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A three-second burst escapes before your crysknives sever the beacon's battery—just "
                            "enough thermal signature to draw an Imperial Sardaukar drop-wing plunging down "
                            "toward the southern nursery caves."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Inside the smashed Imperial relay sits a Guild navigation chip stamped with "
                            "Harkonnen routing codes—proving the Steersmen played both sides while taking "
                            "Fremen spice with smiling indifference."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confront the Guild envoy directly—prove you see the same safe time-corridors their Navigators fear.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "The pale Guildsman blanches as you quote the exact blind storm-window blocking his "
                            "Heighliners; terrified of a rival oracle, the Guild kills the satellite free of "
                            "charge and leaves the southern canals unmolested."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                        "extra_effects": [("char_guild_tleilax", "pPrescience_Humility", 0.16)],
                    },
                    {
                        "text": (
                            "Startled by your impossible warning, the Guild faction panics and whispers to "
                            "Emperor Shaddam that a dangerous storm-nexus has formed in the deep south—triggering "
                            "a sudden Sardaukar probe."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Seeing terror flicker behind the envoy's amber contact lenses reveals the secret "
                            "weakness of all prescience: whoever clings solely to safe paths can be blackmailed "
                            "by anyone willing to risk the abyss."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Mask the southern greenery beneath windblown dust decoys rather than surrendering tribal spice hoards.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Fremen weather-watchers release chalk dust into the thermal updrafts, fooling "
                            "the drifting lens into scanning lifeless erg while saving both the tribes' melange "
                            "and the hidden qanats below."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A sudden wind reversal strips away the dust screen over one exposed oasis edge, "
                            "exposing heat signatures that bring Imperial assault lighters diving through the "
                            "twilight clouds."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching skilled desert ecologists outwit prized Imperial orbital machinery "
                            "with chalk dust and ancient wind-lore fills Stilgar's young commandos with "
                            "fierce, laughing confidence that Arrakis itself fights beside them."
                        ),
                        "next": "b1_fedaykin_guerrilla",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_rabban_squeeze",
        "title": "The Beast's Harvest",
        "graph_x": 940,
        "graph_y": 270,
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_harkonnen",
        "ally_npc": "char_stilgar",
        "prose": (
            "Inside the sun-blistered walls of Carthag and Arrakeen, Glossu Rabban carries out his "
            "uncle's cruelest political design: squeezing every desert village dry of water-taxes, "
            "flaying spice crews who miss impossible CHOAM quotas, and hanging suspected Fremen "
            "sympathizers beside the public cisterns so Baron Vladimir Harkonnen can eventually send "
            "glittering young Feyd-Rautha as a beloved savior. Tonight, desperate water-sellers from "
            "the graben towns crawl through darkened ravines to your rock outpost, begging Muad'Dib "
            "to smash Rabban's armored columns before another quarter starves beneath the whip."
        ),
        "options": [
            {
                "text": "Ambush Rabban's tax convoys cleanly and return stolen water-rings to the graben townsfolk.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your raids strip Harkonnen armored crawlers without burning a single market stall; "
                            "grateful villages shelter your water-carriers and guide fresh recruits southward "
                            "toward the hidden catchbasins."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Rabban responds to the humiliation with blind fury, summoning disguised Imperial "
                            "Sardaukar battalions to sweep south of the storm wall in bloody reprisal against "
                            "unprotected sietches."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Returning water-rings in daylight wins fierce devotion across the graben, yet "
                            "Stilgar notes quietly that desperate townsfolk do not cheer a lawful Duke—they "
                            "kneel to a miracle-worker."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Leave Rabban to bleed his own garrisons white while choking every spice harvester in the erg.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Starved of fresh melange shipments and Giedi Prime reinforcements, Rabban's "
                            "command dissolves into drunken paranoia while your unharried desert hydrologists "
                            "quietly expand the deep southern catchbasins beneath an empty sky."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "When Arrakis's spice shipments halt completely, Baron Harkonnen loses patience "
                            "and begs Emperor Shaddam for direct intervention—bringing grey Sardaukar "
                            "hunter-killer craft howling straight across your sheltered southern sanctuary."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Cold Mentat calculation proves mercilessly effective, yet watching Carthag suffer "
                            "so your strategic leverage ripens makes you uncomfortably aware how closely your "
                            "ledger resembles the Baron's."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Unleash night-raids directly on Carthag's officers' halls so Harkonnen terror turns inward.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Fedaykin ghosts scale the black walls before moonrise and leave thirty Harkonnen "
                            "captains dead without losing a man; panic sweeps the northern garrisons as "
                            "Imperial shock troops rush to retaliate."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Rabban's garrison collapses inward into chaos, abandoning the outer perimeter "
                            "pipes and letting your raiders haul salvaged moisture pumps south to feed the "
                            "growing hidden qanats."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Your young commandos return drunk on vengeance, carving chalk hawks into their "
                            "crysknife hilts—reminding you that terror answered with sharper terror never "
                            "stays bottled inside one city."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Evacuate endangered graben families into the hidden botanical windtraps and teach them water-law.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Hundreds of artisans and children slip silently past Rabban's patrols into the "
                            "cool basalt caverns, swelling the hands tending the secret catchbasins and "
                            "binding town and desert into one people."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moving whole families across open rock leaves faint dust trails spotted by high "
                            "Imperial scouts—drawing a swift Sardaukar strike wing southward before the "
                            "refugees reach deep cover."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Old Fremen purists grumble as city-born newcomers learn stillsuit seals beside "
                            "the sacred cisterns—foreshadowing how victory will one day dilute the harsh "
                            "purity of the ancient tribes."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_missionaria_codex",
        "title": "The Planted Myth",
        "graph_x": 940,
        "graph_y": 390,
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_jessica",
        "ally_npc": "char_chani",
        "prose": (
            "By flickering spice-oil flame inside an inner rock cell, Lady Jessica unrolls the secret "
            "Missionaria Protectiva cipher-scrolls her Sisterhood seeded among the Zensunni wanderers "
            "millennia ago. Every soaring hymn the sietches chant around your name—Lisan al-Gaib, Mahdi, "
            "Voice from the Outer World—was engineered on Wallach IX as an emergency shelter for stranded "
            "Sisters. Outside the curtain, Chani waits with her hand on her knife, while ten thousand "
            "faithful voices hum through the cavern stone, waiting for their prophet to claim his destiny."
        ),
        "options": [
            {
                "text": "Expose the planted Missionaria myths openly and ask the Fremen to follow a mortal commander.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Your blunt honesty shocks the elders into fierce respect; Chani grips your hand "
                            "in sunlit relief, and Stilgar's hydrologists bring you straight into the hidden "
                            "southern catchbasins as an honest comrade."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Far from breaking the spell, your refusal of divinity convinces zealous listeners "
                            "that only the true Mahdi would show such humility—and while debate flares, "
                            "Sardaukar lighters strike an outlying sietch."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica watches your candor with bitter tenderness: truth cannot unwrite nine "
                            "hundred years of desert hunger, and to break the prophecy's momentum you may "
                            "have to drink the deadliest cup yourself."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Wield the Missionaria scripture with cold precision to unite every scattered desert tribe instantly.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Speaking the exact ancient cadences brings rival southern naibs weeping to their "
                            "knees; with absolute command secured, you turn immediately toward the sacred "
                            "blue vial to unlock full prescient sight."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Chani steps back from the doorway with shadowed eyes, hurt to see your love "
                            "wrapped in offworld priestcraft; before you can speak, couriers burst in with "
                            "bloody news of a Sardaukar raid."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Harnessing the Sisterhood's own engineered myth feels like riding a sandworm "
                            "without hooks: every word of prophecy magnifies your power while narrowing your "
                            "freedom to a single fiery corridor."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Share every line of the Sisterhood's coded script privately with Chani so she remains unenchanted.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Chani reads the cold Bene Gesserit annotations with furious clarity, then kisses "
                            "your forehead and swears she will always speak plain desert truth to Usul when "
                            "everyone else worships Muad'Dib."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica warns that confiding Sisterhood secrets to a native Sayyadina risks "
                            "splitting Sietch Tabr in two; before the argument cools, smoke rises above the "
                            "southern palmaries under Imperial fire."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Seeing Chani laugh bitterly at Wallach IX's arrogance gives you unexpected "
                            "courage: if one mortal heart knows every trick behind the legend, perhaps you "
                            "can face the Water of Life without losing yourself."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Rewrite the sietch chants around ecological stewardship rather than apocalyptic offworld vengeance.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Blending Kynes's botanical prayers into the ancient rhythm turns fanatic heat "
                            "toward patient craft; tribesmen march southward singing of living dunes and "
                            "guarded waters rather than burning stars."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Hardline zealots twist even your ecological verses into demands for blood "
                            "cleansing—and when Sardaukar raiders strike the nursery ledges, gentle hymns "
                            "are drowned beneath war drums."
                        ),
                        "next": "b1_sardaukar_raid",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica marvels quietly as you bend her Order's scripture to a greener purpose, "
                            "yet whispers that changing a planet's myth still leaves the deepest desert "
                            "paradox untouched beneath the catchbasins."
                        ),
                        "next": "b1_southern_qanat",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_southern_qanat",
        "title": "The Secret Catchbasins",
        "graph_x": 1060,
        "graph_y": 170,
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_chani",
        "prose": (
            "Far beneath the limestone ribs of the southern shield rock, cool emerald water laps gently "
            "against sealed subterranean cliffs—thirty-eight million decaliters hoarded drop by patient "
            "drop from silent windtraps and the water-rings of the dead. Wealth beyond CHOAM's fattest "
            "vaults sleeps inside this echoing dark cathedral, pledged across generations to Pardot "
            "Kynes's three-hundred-year dream of turning Dune into a green paradise. Yet Chani's "
            "hydrologists lay a grim ecological chart across the stone ledge: every new qanat canal "
            "shrinks the arid deep erg where sandtrout and Makers survive."
        ),
        "options": [
            {
                "text": "Decree permanent deep-erg sanctuaries so no greening canal may ever starve Shai-Hulud.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Chani's eyes shine as you codify a living boundary between palmary and wild "
                            "sand; with the tribes united behind sustainable rule, you prepare the bold "
                            "CHOAM ultimatum that will summon Shaddam to Arrakis."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Impatient elders whisper that half a paradise is cowardice, questioning whether "
                            "an offworld prophet truly sees far enough—driving you back toward Sietch Tabr "
                            "to drink the unconverted Water of Life."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Drawing that delicate line between garden and desert exposes a vast biological "
                            "truth: melange and human survival are bound to the harshness of Dune, not its "
                            "comfort."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Accelerate the southern qanat plantings to nourish the growing tribes and fulfill Kynes faster.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Sluice gates lift with a cool thunder that brings weeping tribesmen to their "
                            "knees; flushed with hope, the southern clans back your decisive economic strike "
                            "against the CHOAM spice cartel."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Within weeks, moist air drifts farther south than projected, disturbing wild "
                            "sandtrout nests along the salt rim and forcing you to seek deeper prescient "
                            "clarity in the sacred cavern."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching emerald shoots pierce dry silt stirs a bittersweet ache in Stilgar: "
                            "a green Arrakis will feed his grandchildren, yet it will quietly unmake the "
                            "fierce desert people who built it."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Divert secret catchbasin reserves into war-caches, treating stored water as imperial leverage.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Strategic cisterns along the northern staging passes let ten thousand riders "
                            "prepare an unprecedented strike—giving your CHOAM ultimatum the hard logistic "
                            "teeth to force the Emperor's hand."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Chani confronts you fiercely beside the dark pool, accusing you of turning her "
                            "father's sacred water into siege currency; only a deeper reckoning inside Sietch "
                            "Tabr can bridge the gulf between you."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Measuring thirty-eight million decaliters of sacred tribal water by marching "
                            "troop-days rather than future orchards confirms how swiftly imperial war "
                            "reshapes a desert dreamer into a ruthless sovereign economist."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Trace the lethal water-to-pre-spice reaction in the basin—a weapon capable of ending melange forever.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "The chemical truth detonates behind your eyes: flood one pre-spice mass with "
                            "Water of Death and every sandworm perishes in a chain reaction—compelling you "
                            "to drink the blue bile yourself and verify the vision."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "ascendant",
                        "extra_effects": [("char_atreides", "Golden_Path", 0.08)],
                    },
                    {
                        "text": (
                            "Stilgar grips his crysknife in pale horror as you murmur that water could slay "
                            "every Maker on Arrakis; you pocket the dark revelation quietly and prepare to "
                            "test it against CHOAM and the Guild."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Staring into the black mirror of the catchbasin, you realize the ultimate "
                            "imperial weapon was never House Atomics—it is the power to extinguish the "
                            "very substance that holds civilization together."
                        ),
                        "next": "b1_water_of_life_paul",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_sardaukar_raid",
        "title": "Blood on the Southern Sietch",
        "graph_x": 1060,
        "graph_y": 330,
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_chani",
        "ally_npc": "char_alia",
        "prose": (
            "Imperial assault lighters plummet out of the grey storm-rim while the fighters are afield, "
            "smashing into the sheltered southern nursery sietch. Grey-and-silver Sardaukar pour through "
            "blasted moisture seals; Fremen women, children, and old men strike back with kitchen knives "
            "and bare hands, slaying three imperial shock troopers for every defender lost. Yet the price "
            "tears your chest open when riders drag you to the smoking rock: your infant son Leto lies "
            "slain inside the alcove, and four-year-old Alia has been carried off alive as hostage for "
            "Emperor Shaddam IV."
        ),
        "options": [
            {
                "text": "Hold grieving Chani beside the cooling stone and refuse to let rage blind your strategic mind.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "You weep quietly beside Chani until grief crystallizes into razor poise; rising "
                            "clear-eyed, you summon the surviving naibs to the war council to dismantle "
                            "Shaddam's landing force without losing yourselves to slaughter."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Chani's dry, fierce anger scorches your calm—she demands Shaddam pay for your "
                            "son's water before sunset, driving you straight to the transmitter to issue a "
                            "shattering CHOAM ultimatum."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Mastery over sorrow keeps your hand steady, yet an eerie chill haunts you: "
                            "part of your prescient mind had already mourned little Leto weeks ago, making "
                            "even a father's grief feel half-rehearsed."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Swear by your son's spilled water that no Sardaukar legion will ever leave Arrakis alive.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "A terrifying howl rises from every wounded survivor around the smoking cavern; "
                            "messengers scatter on Makers across the erg to summon every southern naib for "
                            "total war against the Padishah Emperor."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Fierce vengeance fuels your broadcast straight into the orbital frequencies—"
                            "announcing to CHOAM and the Great Houses that Muad'Dib will break Arrakis's "
                            "spice supply unless Shaddam answers in person."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "As your blood-oath echoes across the blackened stone, you feel the last flimsy "
                            "dam against the galactic jihad crack wide open—grief has handed the fanatic "
                            "chorus its sacred martyr."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Trust pre-born Alia's uncanny nerve inside the Imperial camp and turn her capture into a dagger.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Through your faint psychic bond you sense Alia calmly smiling inside a Harkonnen "
                            "guard-ship, hiding a poisoned needle beneath her sash; knowing she is no helpless "
                            "child, you force Shaddam downward via CHOAM blackmail."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "ascendant",
                        "extra_effects": [("char_alia", "Jihad_Restraint", 0.12)],
                    },
                    {
                        "text": (
                            "Jessica breaks down in horror at using a four-year-old girl as a tactical blade, "
                            "forcing an anguished clash before the gathered desert chiefs at the war council."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Alia sends back a razor-bright mental laugh—delighted to meet her fat Harkonnen "
                            "grandfather face to face—leaving you chilled by how eagerly the ancestral tide "
                            "inside her welcomes bloodshed."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "subversive",
                        "extra_effects": [("char_alia", "Ancestral_Self", -0.10)],
                    },
                ],
            },
            {
                "text": "Broadcast cold Landsraad proof of Sardaukar atrocities to shatter Shaddam's noble coalition in orbit.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Captured Sardaukar dog-tags and bloody uniform seals hit every Great House relay "
                            "in orbit; panic ripples through the Landsraad armada as your CHOAM ultimatum "
                            "corners Shaddam IV completely."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The Great Houses hesitate behind Guild censorship, caring far more for their "
                            "melange dividends than dead desert children—proving only the assembled Fremen "
                            "war council can deliver real justice."
                        ),
                        "next": "b1_desert_council_war",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even while appealing to Landsraad law, you see the hollow rot beneath the Great "
                            "Houses' chivalry: they will denounce Shaddam's crime only once you hold a knife "
                            "against their spice supply."
                        ),
                        "next": "b1_choam_ultimatum",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_choam_ultimatum",
        "title": "The Spice Chokehold",
        "graph_x": 1160,
        "graph_y": 250,
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_irulan",
        "prose": (
            "Above Arrakis's bruised amber atmosphere hang hundreds of vast Spacing Guild Heighliners "
            "packed with Great House legions and panicked CHOAM directors—all drawn across space by the "
            "sudden death of melange exports. From a wind-scoured basalt ridge overlooking the northern "
            "basin, you open a narrow-beam comm-laser directly to the Imperial flagship. Emperor Shaddam IV "
            "expects a cornered desert rebel pleading for exile; instead, the calm voice of Paul-Muad'Dib "
            "shatters ten thousand years of Faufreluches complacency and drags the Padishah Emperor down "
            "onto the Arrakeen plain."
        ),
        "options": [
            {
                "text": "Threaten total destruction of Arrakis's pre-spice cycle—declaring that whoever can destroy rules.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Dead silence falls across the Imperial channel as Guild Navigators scream in "
                            "terror behind the throne; Shaddam lands his silver pavilion on the basin floor, "
                            "straight beneath your primed Family Atomics."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Shaddam mistakes your calm warning for a desperate bluff and drops directly onto "
                            "the Arrakeen flatlands behind heavy shields—inviting a headlong confrontation "
                            "inside his guarded silver pavilion."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Spoken aloud to the entire Imperium, that ruthless maxim binds you forever: "
                            "once civilization knows one man can extinguish melange, every faction in space "
                            "must either kneel or assassinate you."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Invoke formal Landsraad grievance and summon Shaddam to answer publicly for House Atreides's murder.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Your legal indictment sends shockwaves across the orbiting Great Houses; unable "
                            "to order orbital bombardment without triggering Landsraad revolt, Shaddam "
                            "descends onto Arrakeen to settle matters inside his pavilion."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Shaddam jams your legal broadcast and deploys five Sardaukar legions around "
                            "the Arrakeen rim—leaving you no path through his iron perimeter except breaking "
                            "the limestone Shield Wall itself."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hearing Duke Leto's rightful heir speak in ancient court cadence rattles the "
                            "Emperor's advisers far more than threats—for Princess Irulan's scribes already "
                            "know Shaddam broke the Great Convention first."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Deliver your ultimatum in rolling Chakobsa war-cadence so the Imperium hears the desert itself awaken.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Imperial translators stumble over the ancient hunting dialect while ten thousand "
                            "hidden Fremen howl behind your ridge; blinded by arrogance, Shaddam arrays his "
                            "flanks right below the Shield Wall charges."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Dismissing your war-chant as tribal theater, Shaddam lands his golden ship in "
                            "the center of the plain with mocking pomp—setting the stage for your strike "
                            "straight into the royal hall."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "As your fierce war-cadence carries across the static-charged heavens, you "
                            "notice even scarred Gurney shivering beside the comm-laser—Caladan's gentle "
                            "boy has vanished completely inside the waking thunder of Arrakis."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Send a private coded warning to Princess Irulan proving her father's throne is already mathematically lost.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Irulan decodes your crisp CHOAM share projections in stony silence and convinces "
                            "her father to land in person rather than risk Guild mutiny—opening a direct path "
                            "into the Emperor's silver pavilion."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                        "extra_effects": [("char_irulan", "pFremen_Empire", -0.10)],
                    },
                    {
                        "text": (
                            "Reverend Mother Mohiam intercepts your cipher beside Irulan's sleeve and urges "
                            "Shaddam to fortify the basin immediately—forcing your sappers to blast the "
                            "Shield Wall wide open."
                        ),
                        "next": "b1_shield_wall_atomics",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Irulan sends back a single cool line confirming she understands the dynastic "
                            "price of survival—hinting that the woman who will write your legend already "
                            "studies you like a chess master."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # SPOOL 4: ACT III — THE STORM OVER ARRAKEEN (8 encounters)
    # =========================================================================
    {
        "id": "b1_shield_wall_atomics",
        "title": "Breaching the Shield Wall",
        "graph_x": 1280,
        "graph_y": -100,
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_stilgar",
        "ally_npc": "char_harkonnen",
        "prose": (
            "\"Arrakis teaches the attitude of the knife—chopping off what's incomplete and saying: "
            "Now it's complete because it's ended here.\" — Collected Sayings of Muad'Dib.\n\n"
            "A monster Coriolis storm screams out of the west, static lightning blinding Shaddam's "
            "orbiting fleet and shorting out the defensive shields around his landed silver lighter. "
            "Inside the limestone massif of the Shield Wall, your sappers stand over the forbidden "
            "Atreides Family Atomics while twenty colossal sandworms coil behind the dust front, laden "
            "with howling Fedaykin. One turn of the firing key will open the mountains and drop the "
            "desert directly onto five Sardaukar legions."
        ),
        "options": [
            {
                "text": "Fire the Family Atomics against the natural rock wall, invoking the narrow letter of Landsraad law.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "White fire splits the ancient massif into roaring rubble as the storm rushes "
                            "through the breach; riding giant Makers out of the lightning, your Fedaykin "
                            "shatter the Sardaukar lines and surround Shaddam's pavilion."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The blinding flash terrifies the orbiting Guild Steersmen before the dust even "
                            "settles—forcing their pale envoys straight out to intercept you amid the "
                            "smoking wreckage of the Imperial perimeter."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Splitting legal hairs over whether blasting natural stone violates the Great "
                            "Convention reveals an uncomfortable truth of power: every conqueror bends "
                            "humanity's oldest taboos the instant absolute victory stands within reach."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Lead the sandworm charge personally through the storm gap to overwhelm the Sardaukar before they regroup.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Towering titans burst through the amber dust wall like breached Leviathans; "
                            "Imperial gunships spin blindly in the static while Stilgar's riders cut straight "
                            "to the blast doors of the Emperor's silver hull."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Sardaukar lasguns rake the flank of your charging Makers before static kills "
                            "their sights; cutting through the burning trench, you trap two panicking Guild "
                            "emissaries fleeing the Emperor's lighter."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching Shai-Hulud crush gilded imperial armor beneath roaring dunes thrills "
                            "every drop of desert water in your veins—yet even amidst victory you hear the "
                            "roaring engine of the coming jihad."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Direct Gurney and Stilgar to sever the Imperial command relays before the first Maker clears the breach.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "With every communications spire severed in ninety seconds, Shaddam's legions "
                            "collapse without calling orbital fire; Guild navigators above instantly open "
                            "an emergency channel begging to parley."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "A lone Sardaukar vanguard holds the ridge longer than projected, drawing Gurney "
                            "into fierce steel-to-steel combat while you push through the breached outer "
                            "bulkhead of Shaddam's pavilion."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Executing a battle foreseen down to every falling antenna leaves an uncanny "
                            "silence inside your skull—victory feels less like glory than turning the next "
                            "heavy page of stone."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order strict quarter for broken Imperial platoons once the lighter's perimeter collapses in the dust.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Startled Sardaukar veterans drop their blades as your Fedaykin accept surrender "
                            "under strict command; stepping cleanly over unbroken lines, you enter the "
                            "Emperor's trembling silver pavilion."
                        ),
                        "next": "b1_emperor_pavilion",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Fanatic troopers ignore your restraint along the eastern flank until Stilgar "
                            "roars them back; amid the acrid smoke, Guild emissaries rush forward pleading "
                            "for immediate terms."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Sparing captured legionnaires earns grudging awe from Imperial officers, yet "
                            "the Guild Steersmen watching from the breach realize mercy only makes a "
                            "usurper harder for the Landsraad to hate."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_emperor_pavilion",
        "title": "The Silver Pavilion of Shaddam IV",
        "graph_x": 1380,
        "graph_y": 80,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_alia",
        "ally_npc": "char_irulan",
        "prose": (
            "Acrid ozone drifts inside the shattered blast doors of the Emperor's vast silver hull. "
            "In the middle of the mosaic floor lies Baron Vladimir Harkonnen—dead, felled minutes ago "
            "by four-year-old Alia's poisoned gom jabbar while the Baron's own stunned guards watched "
            "in horror. Beneath the tarnished Golden Lion canopy stands Emperor Shaddam IV in grey-and-gold "
            "Sardaukar dress, pale with fury beside Princess Irulan, silent Count Fenring, two sweating "
            "Guild Steersmen, and old Reverend Mother Mohiam glaring venomously at your little sister."
        ),
        "options": [
            {
                "text": "Step calmly past the Baron's corpse and claim the Arrakeen hall by blood-right and Landsraad law.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Shaddam's lips whiten as you address him as peer and victor; before the "
                            "Emperor can summon his last retainers, the two amber-eyed Guildsmen lunge "
                            "forward to break the deadlock themselves."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Reverend Mother Mohiam steps out from behind the throne, her ancient voice "
                            "cracking with outrage as she denounces both your claim and the pre-born child "
                            "standing unblinking beside you."
                        ),
                        "next": "b1_mohiam_confrontation",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Glancing down at your dead grandfather's swollen face brings no triumph—only "
                            "a sharp awareness of Princess Irulan measuring every line of your posture for "
                            "the histories she will write."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Draw little Alia calmly to your side so the Imperial court sees Atreides steel, not a monster.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Alia slips her small, blood-stained hand into yours with fierce dignity; "
                            "Reverend Mother Mohiam hisses 'Abomination!' across the marble floor, bringing "
                            "the Sisterhood's ancient feud directly to a head."
                        ),
                        "next": "b1_mohiam_confrontation",
                        "slope": "ascendant",
                        "extra_effects": [("char_alia", "Ancestral_Self", 0.10)],
                    },
                    {
                        "text": (
                            "The courtiers recoil in superstitious dread from the tiny child who slew a "
                            "Great House Baron; seizing the panicked hush, the Guild emissaries press forward "
                            "to test your grip on Arrakis."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Alia murmurs softly against your thigh that the old Baron screamed wonderfully "
                            "as he died—a chilling spark of glee that reminds you Mohiam's hatred is not "
                            "entirely built on lies."
                        ),
                        "next": "b1_mohiam_confrontation",
                        "slope": "subversive",
                        "extra_effects": [("char_alia", "Ancestral_Self", -0.08)],
                    },
                ],
            },
            {
                "text": "Demand Shaddam's immediate, bloodless abdication to spare the remaining orbital fleets above Dune.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Princess Irulan glances swiftly toward the sweating Guildsmen, recognizing your "
                            "restraint as the only bridge out of ruin; the Steersmen step forward immediately "
                            "to confirm whether your threat holds."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Shaddam sneers at your offer of mercy while Mohiam whispers sharply in his ear, "
                            "convincing the fallen sovereign to test whether a desert upstart can withstand "
                            "Bene Gesserit command."
                        ),
                        "next": "b1_mohiam_confrontation",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as you offer bloodless surrender, ten thousand Fedaykin press tighter "
                            "against the smashed bulkhead behind you—making Shaddam realize your restraint "
                            "is the thin thread keeping him alive."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Face the Padishah Emperor in dust-caked stillsuit leather, scorning every gilded vanity of Kaitain.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Standing reeking of ozone, desert sweat, and melange beneath the crystal lamps, "
                            "you strip away ten millennia of court theater; Mohiam surges forward in icy "
                            "fury to reassert the Sisterhood's sway."
                        ),
                        "next": "b1_mohiam_confrontation",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Stilgar's warriors thump their crysknife hilts in deafening approval, frightening "
                            "the Guild agents into stepping straight between you and the Lion Throne before "
                            "the Fremen sack the ship."
                        ),
                        "next": "b1_guild_standoff",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Shaddam stares at your dust-sealed collar as though gazing at an alien force "
                            "from beyond civilization—failing to see that Mohiam already recognizes the "
                            "dangerous tool her own Order forged."
                        ),
                        "next": "b1_mohiam_confrontation",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_guild_standoff",
        "title": "The Navigators' Blind Abyss",
        "graph_x": 1490,
        "graph_y": -100,
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_stilgar",
        "prose": (
            "Two tall Spacing Guild emissaries step forward beneath the tilted chandelier, their "
            "spice-stained eyes widening behind dark contact lenses as they probe the immediate future "
            "and slam headlong into a blank wall of absolute night. Around your wrists hang Fremen "
            "transmitters wired to water-death caches poised over the deep pre-spice masses. One spoken "
            "order from you destroys melange forever, stranding every Heighliner in the dark between "
            "stars. Shaddam IV watches in speechless shock as the proud monopolists of space begin to "
            "tremble before a desert duke."
        ),
        "options": [
            {
                "text": "Hold the Water of Death poised until the Guild orders every Great House fleet home immediately.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The senior Guildsman breaks first, barking frantic codes that scatter the "
                            "Landsraad armada from orbit; cornered and desperate, Feyd-Rautha steps forward "
                            "through the cleared silence invoking ancient kanly."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "As the Guild kneels before your ruthless ultimatum, Feyd-Rautha vaults over "
                            "his uncle's corpse with twin blades gleaming—turning the stunned hall straight "
                            "into a lethal arena of steel."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Breaking the Spacing Guild in sixty seconds proves a stark law of power: "
                            "interstellar empire was never built on warships, only on the silent cowardice "
                            "of those who refuse to risk chaos."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Guarantee regulated spice quotas in exchange for permanent Fremen sovereignty over Arrakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Relieved that the Makers will survive under desert stewardship, the Guildsmen "
                            "bow stiffly and withdraw orbital support from Shaddam—leaving only Feyd-Rautha "
                            "to challenge your claim by ritual knife."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Seeing the Guild abandon his throne for a commercial treaty enrages Shaddam's "
                            "camp; Feyd-Rautha seizes the moment and charges across the mosaic floor with "
                            "a poisoned Harkonnen blade."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The Steersmen sign away Shaddam's dynasty without a blink—yet their veiled "
                            "glances warn that Guild navigators never forgive the man who taught them how "
                            "fragile their monopoly truly is."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Condemn the Guild's safe, narrow prescience openly for condemning humanity to stagnant decay.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.05,
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Your scorching indictment strikes the Navigators dumb; they retreat before a "
                            "prophet who sees beyond safe harbors, clearing the polished floor for the "
                            "blind, perilous duel Feyd-Rautha demands."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                        "extra_effects": [("char_atreides", "Tyranny_Scattering", 0.12)],
                    },
                    {
                        "text": (
                            "Stung by your prophecy of stagnation, the Guild emissaries hiss that even "
                            "you stand inside a blind nexus right now—just as Feyd-Rautha lunges out of "
                            "the crowd with drawn steel."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Speaking of humanity's need to break free of safe corridors echoes strangely "
                            "inside your skull—a distant foreshadowing of a far harsher golden tyranny no "
                            "one in this room can yet imagine."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Command the Guild to refuse offworld transport to Fremen raiders, trying to contain the jihad.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "The bewildered Steersmen agree swiftly, amazed that a conqueror would fence "
                            "in his own zealous army; Stilgar frowns uneasily as Feyd-Rautha steps forward "
                            "to invoke the blood-feud of kanly."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Fedaykin captains murmur in sudden dismay at being grounded on Dune, and "
                            "Feyd-Rautha exploits the ripple of distraction—hurling himself forward in a "
                            "vicious bid to claim the Emperor's champion-right."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as the Guild accepts your quarantine order, a grim prescient chill warns "
                            "that once the Great Houses hear of weakness, they will force the crusade off "
                            "Arrakis themselves."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_mohiam_confrontation",
        "title": "Silence, Old Woman",
        "graph_x": 1490,
        "graph_y": 140,
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_jessica",
        "ally_npc": "char_alia",
        "prose": (
            "Reverend Mother Gaius Helen Mohiam rises like a black hawk behind Shaddam's silver chair, "
            "her voice trembling with nine thousand years of wounded command. Pointing a gnarled finger "
            "at four-year-old Alia, she shrieks the Sisterhood's oldest anathema—Abomination!—and turns "
            "the full harmonic lash of Bene Gesserit Voice onto you, demanding you kneel and surrender "
            "your unscheduled bloodline to Wallach IX. Across the ruined hall, Jessica holds her breath "
            "as Caladan's boy faces the inquisitor who once held the gom jabbar against his neck."
        ),
        "options": [
            {
                "text": "Shatter Mohiam's command with the full thunder of Voice and force the old Truthsayer to silence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "'Silence!' Your resonant pitch slams Mohiam physically back against the throne "
                            "rail, breaking her hold over the court; into that stunned hush steps Feyd-Rautha "
                            "Harkonnen, invoking kanly by naked blade."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Mohiam staggers backward gasping in shock while Jessica shivers at the sheer "
                            "imperial force in your throat—and Feyd-Rautha wastes no breath on ritual before "
                            "lunging forward with flashing blades."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Watching the supreme Truthsayer of the Imperium cower before her own weapon "
                            "confirms your absolute autonomy—yet her horrified eyes whisper that breaking "
                            "the Sisterhood's chains leaves no guardrail over your line."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Stand directly in front of Alia and swear no Sisterhood tribunal will ever lay hands on her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Alia lifts her chin with shining, ferocious loyalty while Mohiam retreats in "
                            "icy defeat; Shaddam realizes his witches cannot save him and nods grimly as "
                            "Feyd-Rautha claims the challenger's circle."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                        "extra_effects": [("char_alia", "Ancestral_Self", 0.12)],
                    },
                    {
                        "text": (
                            "Mohiam spits a final venomous curse predicting that the dead inside Alia will "
                            "devour your dynasty—and before the echo fades, Feyd-Rautha springs across the "
                            "tiles to settle blood with blood."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Shielding your pre-born sister honors family above doctrine, though catching "
                            "Jessica's haunted glance across the room tells you that love alone will have "
                            "to wrestle ten thousand ghosts in the years ahead."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Offer the Sisterhood quiet survival as Imperial counselors if they abandon all plots against your house.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Mohiam lowers her hooded head a cautious fraction, calculating how to preserve "
                            "her Order inside your new reign—yet Shaddam refuses bloodless compromise and "
                            "unleashes Feyd-Rautha into the formal duel circle."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica objects sharply that bargaining with Mohiam invites poison into your "
                            "future court; while mother and Truthsayer lock eyes, Feyd-Rautha seizes the "
                            "gap and launches a deadly blade assault."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Mohiam agrees smoothly with folded hands, yet her sidelong glance toward "
                            "Princess Irulan betrays everything: the Bene Gesserit never surrender a "
                            "bloodline—they merely shift to a slower century."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Remind Mohiam that human love shattered her nine-thousand-year calculation before Arrakis ever began.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "For the first time in a century, Mohiam has no retort; Jessica's eyes fill "
                            "with quiet vindication as the room parts cleanly for Feyd-Rautha's formal "
                            "kanly challenge before the Lion Throne."
                        ),
                        "next": "b1_feyd_duel_prelude",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Mohiam mocks your fragile sentimentality aloud, sneering that mortal love "
                            "never turned a poisoned Harkonnen blade—her bitter taunt cueing Feyd-Rautha's "
                            "blinding rush across the shattered Imperial mosaic floor."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Praising unpredictable human love feels fiercely liberating—and a heartbeat "
                            "later Count Fenring's quiet presence reminds you that contingency cuts both "
                            "ways when steel leaves its sheath."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_feyd_duel_prelude",
        "title": "Kanly Before the Throne",
        "graph_x": 1600,
        "graph_y": 20,
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_harkonnen",
        "ally_npc": "char_chani",
        "prose": (
            "Feyd-Rautha Harkonnen strips away his black velvet tunic, revealing oiled arena muscle "
            "and twin dark blades strapped at his waist. Invoking ancient kanly as Emperor Shaddam's "
            "champion, he challenges you to single combat for the fate of Dune and the Imperium. "
            "Instantly your prescience snaps stone-blind—an impenetrable gray storm swallowing the next "
            "five minutes. Beside Shaddam's chair stands Count Hasimir Fenring, a genetic eunuch and "
            "failed Kwisatz Haderach whose mere proximity blinds every oracle, while Jessica whispers "
            "the Sisterhood's hypnotic freeze-word designed to paralyze Feyd mid-strike."
        ),
        "options": [
            {
                "text": "Draw your crysknife cleanly and refuse Jessica's whispered Bene Gesserit control-word altogether.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "'I will not use it!' Your sharp refusal stuns Mohiam and thrills Chani's fierce "
                            "desert pride; you step onto the polished mosaic with nothing between you and "
                            "death except blade, nerve, and honor."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica grips her shawl in white-knuckled dread as you discard her safest "
                            "safeguard, while Feyd-Rautha laughs wolfishly and drops into his low Giedi "
                            "Prime arena crouch."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Refusing the implanted trigger breaks the last invisible thread connecting you "
                            "to Wallach IX—leaving you strangely light-hearted inside the blind fog where "
                            "even a prophet can finally bleed."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Scan Feyd's gilded hip-buckle for hidden spring needles while accepting the blind nexus calmly.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Without relying on a single foreseen frame, your trained eyes spot the faint "
                            "silver glint of a poison stud above Feyd's right hip; balanced on the balls "
                            "of your feet, you welcome the first strike."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Feyd notices your sharp gaze dropping toward his belt and shifts instantly to "
                            "a left-handed feint, forcing you to react purely by muscle memory as steel "
                            "sings across the hall."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Across the circle Count Fenring inclines his head a hair's breadth in silent "
                            "recognition—two creatures outside ordinary fate acknowledging that only living "
                            "choice exists inside this shadow."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Salute Chani and Stilgar in the desert tahaddi stance so Fremen law governs the Imperial floor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Chani chants the ancient blessing of the knife and Stilgar echoes 'May thy "
                            "knife chip and shatter!'—rattling Feyd-Rautha's polished arena arrogance "
                            "before the first steel even crosses."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Shaddam sneers at the harsh desert cadence echoing inside his silver ship, "
                            "and Feyd answers with a mocking spit onto the tiles before exploding toward "
                            "your throat."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Invoking Fremen ritual inside the Padishah pavilion tells every horrified noble "
                            "what comes next if you live: the customs of Kaitain are ending right here on "
                            "Arrakeen stone."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hold Jessica's hypnotic trigger word coiled silently on your tongue against Harkonnen poison treachery.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Cold pragmatism steady behind your ribs, you keep the Sisterhood's hidden "
                            "lever ready in case Feyd springs an illegal soporific—stepping into blade "
                            "range with ruthless imperial poise."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Dividing your focus between Voice syllable and physical footwork costs half "
                            "a beat of balance, giving Feyd-Rautha's razor lunge a terrifying opening as "
                            "the bout erupts."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Keeping Wallach IX's secret leash tucked behind your teeth forces a grim "
                            "confession: even the Kwisatz Haderach is tempted to cheat when mortality "
                            "strips away his oracle."
                        ),
                        "next": "b1_feyd_duel_climax",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_feyd_duel_climax",
        "title": "May Thy Knife Chip and Shatter",
        "graph_x": 1700,
        "graph_y": 20,
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_harkonnen",
        "ally_npc": "char_irulan",
        "prose": (
            "Milky sandworm tooth rings sharply against poisoned Harkonnen steel across the Emperor's "
            "mosaic tiles. Feyd-Rautha fights with blinding ferocity, feinting low before springing a "
            "concealed soporific needle from his hip that scratches your upper arm with burning fire. "
            "Your muscles drag for a terrifying instant as you slam backward onto the stone, Feyd's "
            "weight pinning your wrist while his black dagger inches down toward your throat. Inside "
            "the blind shadow cast by Count Fenring, no vision can save you—only nerve, breath, and "
            "the brutal truth of who you are."
        ),
        "options": [
            {
                "text": "Burn out the poison with prana-bindu control, twist Feyd's wrist, and drive your crysknife upward.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your internal chemistry neutralizes the soporific in one savage pulse; flipping "
                            "Feyd's momentum over your shoulder, you end the Harkonnen heir cleanly and "
                            "rise facing Princess Irulan's stunned composure."
                        ),
                        "next": "b1_irulan_betrothal",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The blade enters beneath Feyd's jaw with a wet crunch that silences the whole "
                            "pavilion; breathless and blood-spattered, you hear ten thousand Fremen outside "
                            "roaring as the gates swing wide."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "As Feyd's cruel eyes glaze beneath yours, you feel the eerie grief of slaying "
                            "your own shadowed twin—leaving Princess Irulan stepping forward as the sole "
                            "bridge left standing for House Corrino."
                        ),
                        "next": "b1_irulan_betrothal",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Finish Feyd swiftly, then meet Count Fenring's gaze as Shaddam screams for the assassin to kill you.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Exhausted and defenseless over Feyd's corpse, you look straight into Fenring's "
                            "killer eyes; seeing a kindred soul, the Count quietly refuses his Emperor's "
                            "command, clearing the floor for Irulan's treaty."
                        ),
                        "next": "b1_irulan_betrothal",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Fenring's shocking refusal snaps Shaddam's last nerve; the fallen Emperor "
                            "slaps his oldest friend while your Fedaykin flood the pavilion, pushing you "
                            "straight to the balcony above the roaring army."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Alive only because a blind killer chose compassion over duty, you step back "
                            "from Feyd's body humbled to the bone—reminded that no prescient empire ever "
                            "controls the finest human moments."
                        ),
                        "next": "b1_irulan_betrothal",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Rise blood-streaked over the fallen Harkonnen and let the roaring Fedaykin acclaim shatter the hall.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "'Muad'Dib! Muad'Dib!' The thunderous chant shakes loose flakes of gilded "
                            "plaster from Shaddam's ceiling, sweeping you directly past court niceties "
                            "toward the waiting legions beyond the bronze doors."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Princess Irulan steps calmly through the deafening roar without flinching, "
                            "reminding you in clear Imperial cadence that conquest by steel still requires "
                            "a legal key to the CHOAM throne."
                        ),
                        "next": "b1_irulan_betrothal",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Standing drenched in Harkonnen blood while fanatics shout your name like thunder "
                            "brings a sudden sickening flash: the vision from the buried stilltent is no "
                            "longer a dream—it stands outside the door."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Wipe your crysknife without flourish and declare simply that House Harkonnen's blood-feud is finished.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Your austere restraint cuts deeper than any boast; Mohiam bows her head in "
                            "silent concession while Princess Irulan steps forward alone to negotiate the "
                            "dynastic surrender of House Corrino."
                        ),
                        "next": "b1_irulan_betrothal",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The quiet ending of an ancient blood-feud leaves the victorious Fremen hungry "
                            "for their next horizon—Stilgar opens the towering pavilion doors onto a sea "
                            "of raised crysknives waiting for your word."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Ending the Baron's line cleanly satisfies Duke Leto's ghost, yet as your "
                            "prescience floods back in blazing amber, you realize defeating your enemy "
                            "was the easiest test Arrakis had prepared."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_irulan_betrothal",
        "title": "History Will Call Us Wives",
        "graph_x": 1800,
        "graph_y": -60,
        "primary_axis": "Fremen_Empire",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_irulan",
        "ally_npc": "char_chani",
        "prose": (
            "With Feyd-Rautha cold upon the stone and Shaddam IV reduced to a broken shadow, Princess "
            "Irulan steps into the center of the quiet pavilion wearing immaculate Imperial white. "
            "Tall, poised, and Bene Gesserit-trained, she is the legal key that turns desert conquest "
            "into uncontested sovereignty over the Golden Lion Throne and CHOAM's majority shares. "
            "Across the room, Chani's dark eyes flash with fierce desert hurt as she hears your royal "
            "demand for the Princess's hand—until Lady Jessica lays a gentle arm across her shoulder "
            "and murmurs the bitter consolation of concubines."
        ),
        "options": [
            {
                "text": "Claim Irulan's hand in state title only, swearing openly that Chani alone will bear your heirs.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Chani lifts her chin in fierce relief as Jessica whispers softly that history "
                            "will call them wives; Irulan accepts the cold bargain with icy dignity, masking "
                            "a wound that will simmer for twelve long years."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "ascendant",
                        "extra_effects": [("char_irulan", "Bene_Gesserit_Autonomy", -0.10)],
                    },
                    {
                        "text": (
                            "Your blunt humiliation of the Imperial Princess draws a sharp warning glance "
                            "from Reverend Mother Mohiam; beneath Irulan's poised nod, you sense a patient "
                            "adversary already memorizing every weakness of your court."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Splitting love from throne preserves your bond with Chani tonight, yet locks "
                            "a brilliant, resentful Bene Gesserit inside your palace—planting the quiet seed "
                            "of every conspiracy awaiting your reign."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Grant Irulan true voice as Imperial chronicler and Landsraad envoy to steady the Great Houses.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Irulan's cool eyes widen in guarded surprise as you treat her intellect as "
                            "an asset rather than a trophy; her immediate dispatches soothe panicked Great "
                            "Houses even as the Fremen roar outside."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "ascendant",
                        "extra_effects": [("char_irulan", "pFremen_Empire", 0.10)],
                    },
                    {
                        "text": (
                            "Chani turns sharply away toward the desert doors, stung to see an offworld "
                            "princess granted council at your side before the blood of your murdered son "
                            "has even dried on the southern sand."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Handing the pen of official history to a Corrino princess ensures your dynasty "
                            "sounds civilized to Kaitain—yet already you see how smoothly chroniclers "
                            "transform living men into marble statues."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Seal the Bene Gesserit dynastic bridge openly, trading personal pride for peace among the Houses.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_cmp": "LTE",
                "gate_threshold": 0.25,
                "reactions": [
                    {
                        "text": (
                            "Shaddam signs the abdication parchment with trembling hand while Mohiam bows "
                            "in cautious satisfaction; the legal machinery of the Imperium slides beneath "
                            "your boots as the great doors groan open."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Stilgar's hardened veterans watch the gilded betrothal ritual with silent "
                            "unease, wondering how soon the halls of Kaitain will wash the desert dust "
                            "off their young Mahdi."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Winning the Golden Lion Throne by lawful parchment satisfies the Landsraad's "
                            "etiquette—yet every Guild Steersman watching knows paper peace cannot restrain "
                            "ten thousand armed zealots waiting on the steps."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Warn Irulan privately that your prescience already sees any subtle poison the Sisterhood brews.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "A faint tremor crosses Irulan's marble composure as she realizes no Wallach IX "
                            "whisper escapes your sight; humbled and wary, she kneels to place House "
                            "Corrino's signet beneath yours."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Irulan answers with a thin, razor-sharp smile, reminding you softly that even "
                            "prophets cannot watch every cup forever—leaving a chill between you as the "
                            "balcony doors swing onto Arrakeen."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Threatening your bride on the hour of betrothal reveals the sour core of "
                            "absolute vision: knowing every future betrayal in advance leaves no space "
                            "for mercy—only endless surveillance."
                        ),
                        "next": "b1_jihad_precipice",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_jihad_precipice",
        "title": "The Precipice of the Jihad",
        "graph_x": 1920,
        "graph_y": 20,
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_chani",
        "ally_npc": "char_stilgar",
        "prose": (
            "\"Deep in the desert, a single spark turns dry thorn into a wall of flame; in the Imperium, "
            "that spark wears a human name.\" — Princess Irulan, Arrakis Awakening.\n\n"
            "The bronze doors of the Arrakeen hall burst open onto a sky scrubbing clean from storm-amber "
            "to blazing desert blue. Below the balcony, ten thousand Fedaykin lift milky crysknives in a "
            "deafening tide—'Muad'Dib! Emperor! Mahdi!'—while Guild Heighliners wait in high orbit for "
            "your word to carry green-and-black banners across ten thousand worlds. Beside you, Chani "
            "grips your scarred hand and Stilgar kneels with tears on his weathered cheeks. One heartbeat "
            "remains before twelve years of galactic fire either ignite forever or die on this stone."
        ),
        "options": [
            {
                "text": "Raise your father's ducal signet, claim the Lion Throne, and unleash the Fremen legions across space.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "A volcanic roar shakes the limestone basin as green-and-black banners rise toward "
                            "the waiting Guild transports; the Qizarate is born in a single breath, and "
                            "twelve years of unstoppable holy war sweep the Known Universe."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Chani bows her head beside you in silent grief as Stilgar shouts the war-hymn "
                            "to the heavens; stepping onto the Golden Lion Throne, you feel your boyhood "
                            "burn away inside the furnace of a galactic empire."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as sixty-one billion fates tilt toward ash, a cold prescient certainty "
                            "locks around your ribs: you have won the Imperium completely, only to become "
                            "the prisoner of the immense Keep awaiting you."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ascend the Golden Lion Throne while binding the Qizarate zealots inside strict imperial law.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "You accept the crown with grave restraint, issuing stern edicts to spare "
                            "surrendering worlds—yet already distant Great Houses defy your claim, forcing "
                            "Fremen fleets outward across twelve bloody years of reluctant conquest."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your legal decrees barely carry past the balcony rail before zealous priests "
                            "rewrite them into sacred commandments; you take the throne determined to tame "
                            "the storm, only to discover the storm wears your face."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Twelve years from this morning, sitting inside a palace big enough to swallow "
                            "entire cities, you will measure every compromise made today against the quiet "
                            "conspiracy already coalescing on Wallach IX."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Shatter the ducal signet on the stone, refuse the Lion Throne, and vanish southward with Chani.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_cmp": "LTE",
                "gate_threshold": -0.05,
                "reactions": [
                    {
                        "text": (
                            "Steel rings sharply against limestone as Duke Leto's signet cracks in two; "
                            "naming Stilgar guardian of a fiercely neutral Arrakis, you take Chani's warm "
                            "hand and slip away toward the deep southern dunes before any priesthood can form."
                        ),
                        "next": "page_end_b1_desert_refusal",
                        "slope": "ascendant",
                        "desirability": des_linear(
                            [
                                ("char_atreides", "Jihad_Restraint", -1.1),
                                ("char_atreides", "Prescience_Humility", -0.6),
                                ("char_chani", "pFremen_Empire", 0.5),
                            ],
                            bias=-0.26,
                        ),
                    },
                    {
                        "text": (
                            "You hurl the signet onto the stones—and the crowd roars twice as fiercely, "
                            "hailing your refusal as supreme saintly proof; Stilgar weeps and lifts your "
                            "name onto the war-banners anyway as the Jihad bursts loose."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "As your fingers unclench from the ring, a blinding prescient shockwave reveals "
                            "the Great Houses scorching Arrakis from orbit the instant your deterrent falls; "
                            "sick at heart, you catch the signet and mount the throne."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Step unflinching into the blinding prescient corridor and seize the throne to steer human survival.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_cmp": "GTE",
                "gate_threshold": -0.10,
                "reactions": [
                    {
                        "text": (
                            "Your blue-within-blue gaze locks onto the narrow golden thread running beyond "
                            "twelve years of fire; accepting the terrible crown with open eyes, you step "
                            "forward into the shadowed citadel of Emperor Paul Muad'Dib."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "ascendant",
                        "extra_effects": [("char_atreides", "Golden_Path", 0.12)],
                    },
                    {
                        "text": (
                            "Even as you vow to walk the narrowest path through bloodshed, Chani shivers "
                            "beside your rigid shoulder—already feeling the cold marble distance of the "
                            "Keep closing around the man she knew in Sietch Tabr."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Looking past the cheering legions toward a distant, unthinkable metamorphosis, "
                            "you flinch at the final sacrifice the Golden Path asks—carrying that hidden "
                            "hesitation straight into the haunted years of your Messiah reign."
                        ),
                        "next": "b2_keep_of_muaddib",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
]
