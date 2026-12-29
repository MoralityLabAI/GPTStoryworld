#!/usr/bin/env python3
"""Book IV: God Emperor of Dune (13,724 AG) — Part 2 Scene Specifications.

Covers:
  - spool_b4_act2_hwi (9 encounters): Hwi Noree & The Royal Road
  - spool_b4_act3_climax (first 5 encounters): The Bridge Over the Idaho River
    (Note: the 6th and final climax encounter, b4_golden_path_reckoning, is built
    directly in book4_god_emperor.py with 4 options x 4 reactions = 16 ending routes.)
"""

from __future__ import annotations

from typing import Any, Dict, List

PART2_SCENES: List[Dict[str, Any]] = [
    # =========================================================================
    # SPOOL: spool_b4_act2_hwi (9 encounters)
    # =========================================================================
    {
        "enc_id": "b4_hwi_garden_dialogue",
        "title": "Dialogue in the Sareer Pavilion",
        "prose": (
            "\"How terrible it must be to remember every human touch while wearing armor no touch "
            "can reach.\" — Hwi Noree, Unsent Letter to Ix.\n\n"
            "Amber afternoon light falls across the dry sandstone pavilion overlooking the Sareer. "
            "Your Royal Cart rests motionless beside Hwi Noree's simple woven chair while dry thermal "
            "winds carry cinnamon dust past the colonnade. She speaks without imperial terror or "
            "courtier polish, asking softly whether the boy who loved Ghanima still grieves behind "
            "your enormous gray cowl. Thirty paces away, Moneo stiffens in quiet dread, hearing a "
            "fragile, mortal note wake in your voice for the first time in thirty-five centuries."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_hwi",
        "ally_npc": "char_moneo",
        "graph_x": 3920,
        "graph_y": 420,
        "options": [
            {
                "text": "Confess how fiercely you still remember mortal warmth and ask her to stay near.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Hwi bows her dark head, weeping silently for a grief older than empires, "
                            "yet her human heart still aches toward warmth you cannot give. Days later, "
                            "whispered reports tie her to Duncan Idaho."
                        ),
                        "next": "b4_hwi_duncan_brief_touch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your unguarded tenderness alarms Moneo so sharply that he interrupts with "
                            "urgent diplomatic dispatches: Bene Gesserit Reverend Mothers led by Anteac "
                            "stand at the outer gate begging a spice audience."
                        ),
                        "next": "b4_bene_gesserit_petition",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo expects softness to blunt your vigilance, yet confessing sorrow "
                            "frees Hwi to act with aching honesty—even when lonely midnight draws "
                            "her briefly into Duncan Idaho's grieving arms."
                        ),
                        "next": "b4_hwi_duncan_brief_touch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Answer her pity with austere politics, explaining why humanity must be squeezed hard.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Hwi listens with grave compassion rather than anger, noting softly that "
                            "even predators grow weary of winter. Before she can reply further, "
                            "Reverend Mother Anteac's delegation requests entry below."
                        ),
                        "next": "b4_bene_gesserit_petition",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your iron philosophy leaves Hwi shivering in the warm sandstone breeze, "
                            "mourning the man buried under three millennia of duty. Seeking simple "
                            "human breath that night, she meets Duncan Idaho."
                        ),
                        "next": "b4_hwi_duncan_brief_touch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi recognizes that your harsh lecture is armor raised against your own "
                            "loneliness, not hers. Carrying that quiet insight back to Onn, she watches "
                            "the Sisterhood's black-robed envoys approach your vaults."
                        ),
                        "next": "b4_bene_gesserit_petition",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Ask Hwi gently what Ix truly fears when its engineers look toward the dark stars.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "She admits Ix builds machines against stagnation because your peace feels "
                            "like a golden tomb to restless minds—mirroring the very warning Reverend "
                            "Mother Anteac now brings from Wallach IX."
                        ),
                        "next": "b4_bene_gesserit_petition",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Pressing her about Ixian secrets brings a flicker of loyal pain across "
                            "her face, cooling the sunlit terrace between you. Seeking refuge from "
                            "court chess, Hwi crosses Duncan's path in Onn."
                        ),
                        "next": "b4_hwi_duncan_brief_touch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo hears polite diplomacy where you catch the decisive admission: Ix "
                            "already doubts your immortality. Moments later, the Bene Gesserit envoy "
                            "arrives begging melange to survive the coming thaw."
                        ),
                        "next": "b4_bene_gesserit_petition",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Promise her that neither Fish Speaker nor Worm will ever cage her private conscience.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Your vow of absolute freedom stuns Hwi into radiant, tearful gratitude—and "
                            "it is that very liberty which lets her follow a brief, tragic impulse "
                            "toward Duncan Idaho before the wedding bells."
                        ),
                        "next": "b4_hwi_duncan_brief_touch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo murmurs darkly that granting an Ixian agent unchecked freedom inside "
                            "Onn invites ruin, pointing down the courtyard where Reverend Mother "
                            "Anteac watches every gesture with hawk-sharp eyes."
                        ),
                        "next": "b4_bene_gesserit_petition",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Freeing the one soul you desperately wish to keep proves the human core "
                            "still rules your vast body. That very evening, Duncan Idaho discovers "
                            "Hwi's lamp burning behind cedar shutters."
                        ),
                        "next": "b4_hwi_duncan_brief_touch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_hwi_duncan_brief_touch",
        "title": "The Stolen Night of Hwi and Duncan",
        "prose": (
            "Dawn mist clings to Onn's tiled eaves when Fish Speaker scouts bring the whispered "
            "report you least wished to hear: Hwi Noree and Duncan Idaho shared a single brief, "
            "aching night behind shuttered rooms near the festival square. Two warm, mortal beings "
            "clinging together against the vast dry shadow of a three-thousand-year worm. Beneath "
            "your armored plates, a scorching wave of ancient human jealousy threatens to split your "
            "composure in half—even as the cold statesman in you measures what forgiving them might "
            "cost or unlock."
        ),
        "primary_axis": "Ancestral_Self",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_hwi",
        "ally_npc": "char_duncan",
        "graph_x": 4010,
        "graph_y": 330,
        "options": [
            {
                "text": "Forgive them both in aching silence and proclaim your royal wedding to Hwi at Tuono.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Swallowing the jealous roar of the Worm costs half your breath, yet your "
                            "grace breaks Hwi's heart with awe. When bronze bells ring out your "
                            "betrothal, every Great House shudders."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan refuses your lofty pardon, storming out of Onn swearing no monster "
                            "owns a woman's sorrow—while anxious Ixian aides hurry forward to disclose "
                            "the no-room secret behind Hwi's birth."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi expected exile or execution and instead receives a quiet wedding "
                            "proclamation that turns her tenderness into the keystone of your final "
                            "march down the Royal Road toward Tuono."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confront Ix's delegation immediately and strip open the no-room plot that bred her.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Channeling private agony into razor politics, you summon the trembling "
                            "Ixian technocrats into a locked gallery and force them to unveil the "
                            "blueprints of their prescience-blocking no-chamber."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your furious summons frightens Ix's spies into hiding, yet Hwi steps "
                            "calmly into the storm and offers her hand in ceremonial marriage to "
                            "spare Duncan's blood from the Worm's wrath."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan thinks jealousy drives your crackdown, never realizing you are "
                            "using Ix's panic to inspect the exact field geometry that will someday "
                            "hide human no-ships across deep space."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Summon Duncan alone and release him from Fish Speaker service with clean warrior honor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Handing Duncan his freedom without vengeance shakes the swordmaster far "
                            "deeper than any dungeon. Left behind in Onn, Hwi accepts your solemn "
                            "wedding announcement beneath ringing festival bells."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan warns darkly that releasing him only hastens the day steel meets "
                            "your scales before vanishing toward Tuono. Alone in the vault, Ixian "
                            "engineers reveal their hidden no-room schematics."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo expected a bloody purge of the rebellious ghola and watches instead "
                            "as you elevate Hwi to royal bride—setting every faction in the Imperium "
                            "ablaze with sudden dread."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Let the Worm's jealous tremor show for one heartbeat so neither Ix nor Duncan mistakes you.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "gate_axis": "Jihad_Restraint",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Your blistering roar shakes the bronze lanterns and sends Ixian handlers "
                            "scrambling to buy mercy with their deepest technological secret: the "
                            "design of the prescience-blind no-room."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Hwi stands unflinching inside the cinnamon-choked gale of your fury, "
                            "softly laying her palm against your vibrating cart rail until silence "
                            "returns and you proclaim your wedding to the world."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Showing raw territorial wrath terrifies the hidden Ixian council into "
                            "rushing their prescience-blind no-chamber prototypes straight into full "
                            "starship trials—hastening the exact wild flight your Golden Path requires."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_bene_gesserit_petition",
        "title": "Reverend Mother Anteac's Petition",
        "prose": (
            "Clad in travel-stained black abas smelling of desert dust, three Bene Gesserit "
            "Reverend Mothers led by elderly Anteac kneel before the reinforced bronze spice-vault "
            "doors of Onn. Their melange reserves on Wallach IX have dwindled to bitter dregs; "
            "without your royal stipend, their Truthsayers and genetic archives face slow "
            "suffocation. Listening to Anteac's measured Voice cadence, you hear Lady Jessica's "
            "distant warning across three millennia: the Sisterhood still hopes to outwait the "
            "Tyrant and resume puppeteering human history unless forced to transform forever."
        ),
        "primary_axis": "Bene_Gesserit_Autonomy",
        "secondary_axis": "Ecology_Spice",
        "focal_npc": "char_jessica",
        "ally_npc": "char_hwi",
        "graph_x": 4010,
        "graph_y": 510,
        "options": [
            {
                "text": "Grant them ten kilograms of melange only if they abandon Kwisatz Haderach breeding forever.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Anteac's dark eyes widen in Truthsayer shock as she hears you name their "
                            "deepest heresy—and still she signs. Leaving her stunned, you proclaim "
                            "your scandalous wedding to Hwi Noree."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Anteac masks her Sisterhood defiance behind polite ceremonial liturgy, "
                            "secretly trading coded intelligence with anxious Ixian envoys outside "
                            "your gates—forcing the sudden unveiling of Ix's prescience-proof no-chamber."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica's ancestral shade approves your surgery: starved of easy spice "
                            "and stripped of messianic vanity, the Sisters finally awaken just as "
                            "Onn's wedding bells shatter imperial calm."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Cut their spice ration in half and force Wallach IX to bargain with Ixian innovators.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Desperation drives the Sisterhood straight into pragmatic alliance with "
                            "Ixian architects, pulling the hidden no-room blueprints into the open "
                            "light of your court far ahead of schedule."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Anteac rises without a tremor of complaint, warning quietly that starving "
                            "the only keepers of human memory courts barbarism. Soon after, your "
                            "royal wedding announcement shocks the Landsraad."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi watches your ruthless rationing with quiet grief, yet sees the sharp "
                            "pattern beneath: squeezing Wallach IX forces Sisterhood and Ix alike to "
                            "build refuges invisible to gods."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Whisper a coded clue about Dar-es-Balat so future Sisters inherit your true confession.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Anteac freezes at your archaic desert coordinates, committing every "
                            "syllable to Other Memory for centuries yet unborn. Her silent bow lingers "
                            "as you announce your marriage to Hwi Noree."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Suspecting a mental trap, Anteac counters by revealing Ixian rumors of a "
                            "chamber that blinds even the God Emperor—bringing the no-room crisis "
                            "straight to your vault floor."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Jessica's ancient pride softens inside you as you trust future Reverend "
                            "Mothers to read your bitter journals honestly. Ahead, festival banners "
                            "unfurl for an impossible royal wedding."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Restore their full melange stipend in return for sworn neutrality during your last march.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Relieved beyond courtly poise, Anteac pledges Wallach IX will neither "
                            "hinder your journey nor seize the chaos alone—and quietly hands over "
                            "intelligence detailing Ix's secret no-room."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo mutters that buying the Sisterhood's restraint with scarce spice "
                            "invites the Guild to demand the same tribute. To seize back the court's "
                            "stage, you announce your wedding to Hwi."
                        ),
                        "next": "b4_wedding_announcement",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi smiles softly at your rare mercy toward the old women in black, "
                            "even as Anteac's parting note lays bare the Ixian technology hiding "
                            "from your prescient gaze."
                        ),
                        "next": "b4_no_room_revelation",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_wedding_announcement",
        "title": "The Announcement of the Royal Wedding",
        "prose": (
            "Great bronze bells forged in old Arrakeen boom across the wet plazas of Onn as heralds "
            "proclaim your coming marriage to Ixian Ambassador Hwi Noree in the little canal village "
            "of Tuono. A union impossible in flesh, scandalous to every Fish Speaker priestess, and "
            "electric across the entire Imperium. Moneo spreads frantic diplomatic dispatches across "
            "your cart ledge—fury from the Guild, alarm from Wallach IX, stunned murmurs from the "
            "barracks—while Hwi accepts the plain Atreides ring with eyes glistening like dark river "
            "pebbles."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_hwi",
        "ally_npc": "char_moneo",
        "graph_x": 4090,
        "graph_y": 330,
        "options": [
            {
                "text": "Summon the terrified Guild Navigator immediately and price his silence in scarce spice.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your marriage to Ix's daughter sends the Spacing Guild into icy panic "
                            "over Ixian navigation engines. Within hours, an orange-hazed Steersman "
                            "tank rolls into your hall begging terms."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Before the Guild envoy can clear quarantine, Moneo begs one quiet night "
                            "of private counsel, his weathered hands shaking with warnings about "
                            "Duncan's disappearance along the canyon."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "While the Guild scrambles to read political omens in your wedding ring, "
                            "you slip southward under midnight dust to seal your final ridulian "
                            "journals beneath Dar-es-Balat."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Sit late with Moneo to prepare the Tuono route and acknowledge his silent dread.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Dismissing heralds and musicians alike, you invite your faithful majordomo "
                            "into the lamplit map room where sixty years of unspoken loyalty gather "
                            "into one final, unsparing counsel."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo insists first that your written testimony be locked away from rebel "
                            "raiders before leaving the Citadel, escorting you down into the dry "
                            "crystal vault of Dar-es-Balat."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo expects careful wedding itineraries and finds instead a panicked "
                            "Guild Navigator tank demanding emergency midnight audience to learn "
                            "whether Ixian engineers now own the God Emperor's favor."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Inscribe your wedding vow to Hwi onto ridulian crystal for the deep vault at Dar-es-Balat.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Let centuries yet unborn discover that the Tyrant died loving one mortal "
                            "woman without possessing her. You descend beneath dry dunes to lock the "
                            "final crystal inside Dar-es-Balat."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Before the vault seals close, Guild couriers hammer at the upper gates, "
                            "terrified that your Ixian alliance heralds the death of every mutated "
                            "Steersman in the Imperium."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi touches the etched crystal with quiet wonder before stepping aside "
                            "so Moneo can lay his last heavy warnings across your desk before the "
                            "march to Tuono."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Declare the ceremony open to common villagers, stripping royal pageantry down to bare stone.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Choosing muddy Tuono over Onn's marble cathedral horrifies Fish Speaker "
                            "priests while pulling Moneo to your side for a grave last conversation "
                            "about the unprotected river bridge."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Suspicious Guild agents read the unguarded rural route as deliberate "
                            "imperial bait and wheel their ambassadorial melange tank forward to "
                            "bargain desperately for spice before chaos breaks."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi smiles through misty eyes at the humble village choice, sensing this "
                            "is your farewell gift to humanity. First, you ride to seal the hidden "
                            "archive of Dar-es-Balat."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_no_room_revelation",
        "title": "The Ixian No-Room Revealed",
        "prose": (
            "Inside a windowless silver annex beneath the embassy, Ixian master engineers project "
            "the glowing schematic of their greatest heresy: a no-chamber whose folded field bends "
            "prescient perception the way gravity bends starlight around a dead sun. Paired with "
            "Siona's invisible bloodline, such chambers will soon sprout drive engines—no-ships able "
            "to vanish permanently beyond every Guild Steersman, Bene Gesserit oracle, or future "
            "tyrant. Watching the engineers sweat beneath your gaze, you feel a surge of secret, "
            "exultant triumph: your enemies are forging humanity's wings."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_hwi",
        "graph_x": 4090,
        "graph_y": 510,
        "options": [
            {
                "text": "Demand the Spacing Guild answer this Ixian breakthrough before their spice dries up.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Summoning the Guild Ambassador to inspect Ix's forbidden geometry "
                            "shatters three millennia of smug monopoly in one stroke. Swimming "
                            "frantically in orange melange gas, the Steersman begs terms."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo pleads with you afterward to burn the silver chamber before rebels "
                            "use it to hide an assassination—drawing you into your faithful servant's "
                            "final, heartbreaking counsel."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Rather than smash the forbidden no-chamber, you quietly adapt its "
                            "stealth field shielding for your underground crystal archive at "
                            "Dar-es-Balat so your journals sleep unseen for fifteen centuries."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Commission a buried no-vault beneath Dar-es-Balat to hide your Stolen Journals from time.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "The bewildered Ixian builders never guess why the God Emperor buys their "
                            "anti-oracle vault for his own diaries. Beneath deep desert stone, you "
                            "prepare to seal Dar-es-Balat forever."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Word of the hidden crystal chamber leaks to Guild observers, who rush "
                            "their floating melange tank into your hall terrified you are preparing "
                            "to vanish from the Imperium."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi recognizes immediately that burying a confession meant for distant "
                            "centuries means your own ending stands days away. In the quiet dusk, "
                            "Moneo asks for one final word."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Order Ix to miniaturize the no-field for starships, funding the future Scattering quietly.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Bene_Gesserit_Autonomy",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "The Ixian engineers stare in speechless disbelief as you bankroll the "
                            "exact ship hulls that will break imperial control forever. Outside, "
                            "Moneo waits to deliver his final grave warning."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Guild spies intercept your royal shipbuilding contract before the ink "
                            "dries, bringing a trembling Steersman tank to your floor to barter "
                            "ancient loyalty against Ix's mechanical rebellion."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi grasps the breathtaking paradox of a tyrant paying for humanity's "
                            "escape vessels and presses her hand to her throat. Together you turn "
                            "toward the sealed crypt of Dar-es-Balat."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Step inside the active no-room beside Hwi to taste one precious hour unseen by fate.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "When the silver hatch latches shut, every future corridor drops away "
                            "into blissful, quiet present tense beside Hwi's breathing. Refreshed "
                            "and resolved, you ride to seal Dar-es-Balat."
                        ),
                        "next": "b4_stolen_journals_seal",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your sudden hour of total invisibility sends shockwaves through the "
                            "Citadel guard and leaves Moneo gray with terror when you emerge, "
                            "begging for one candid final counsel."
                        ),
                        "next": "b4_moneo_final_counsel",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Across the stars, every Guild Navigator feels the golden thread snap "
                            "blank for sixty agonizing minutes—dragging their ambassadorial tank "
                            "straight to your door in sheer existential dread."
                        ),
                        "next": "b4_guild_navigator_bargain",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_guild_navigator_bargain",
        "title": "The Steersman in the Orange Tank",
        "prose": (
            "Suspended inside swirling amber melange gas behind heavy armored plaz, the Guild "
            "Ambassador folds his webbed fingers and clicks urgently through a brass vocoder. "
            "His bloated, water-pale brow presses close to the glass as he confesses the terror "
            "gripping Junction: the prescient lanes around Rakis are dissolving into milky fog, "
            "and Ixian navigation engines threaten to render every Steersman obsolete. Pressing your "
            "massive sandtrout snout near the misty glass, you taste the Guild's ancient addiction "
            "and hold every Heighliner in the cosmos by one dry breath."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_guild_tleilax",
        "ally_npc": "char_moneo",
        "graph_x": 4170,
        "graph_y": 270,
        "options": [
            {
                "text": "Threaten to choke off their spice completely unless they keep Rakis isolated until dawn.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The Steersman convulses inside his orange cloud and swears every "
                            "Heighliner will hold orbital silence until your final ceremony ends. "
                            "At daybreak, the bridal procession rolls onto the Royal Road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Driven to panic by your chokehold, Guild agents leak orbital telemetry "
                            "of your Tuono timetable straight to Siona's rebels—guiding Duncan Idaho "
                            "onto the rain-slick ridge above the bridge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo hears ruthless monopoly where the Navigator finally grasps the "
                            "terrifying truth: after you die, no single planet will ever ration "
                            "the stars again. Your caravan forms for Tuono."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Reveal that Ixian machines and Siona's blood will break prescient travel forever.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "The Ambassador recoils into the deepest corner of his tank, mourning "
                            "ten thousand years of gilded safety already crumbling. Above the Idaho "
                            "gorge, Duncan sights the canyon road waiting for you."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Refusing to accept extinction, the Steersman vows Junction will finance "
                            "Tleilaxu synthetic melange at any price before rolling away. Outside, "
                            "your royal wedding cortege readies for Tuono."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Your blunt autopsy of Guild power paradoxically frees the Steersman "
                            "from courting your throne—leaving the sky clear while Duncan and Siona "
                            "prime Nayla's lasgun above the canyon."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Grant the Guild one final spice reserve if they carry future emigrants into the dark.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "The baffled Steersman accepts your sealed spice warrant, pledging giant "
                            "Heighliners to open uncharted rim corridors when famine breaks. Dawn "
                            "gilds the basalt road as your bridal procession departs."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Deeply suspicious of sudden imperial generosity, Guild observers "
                            "double-cross your escort schedules to test whether rebels can topple "
                            "you first—placing Duncan directly above the Idaho suspension span."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo watches in quiet astonishment as you bribe the empire's oldest "
                            "parasite into becoming the ferryman of the Great Scattering. Ahead, "
                            "the Royal Road winds downward toward Tuono."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Trade harsh monopoly terms with Guild and Ix together so neither owns humanity alone.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "Playing Steersman gas against Ixian circuitry locks both cartels into "
                            "mutual rivalry while freeing your final hours. Out on the wet cliffs, "
                            "Duncan watches your caravan leave Onn."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Both monopolies sense your grip shifting from eternal rule toward cold "
                            "brokerage and quietly align their industrial ledgers for the coming "
                            "vacuum. Mist gathers along the Royal Road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "The bloated Steersman rolls out convinced you are preserving cautious "
                            "imperial balance, never suspecting your final bridal ride toward the "
                            "river bridge will shatter every ledger in Junction."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_moneo_final_counsel",
        "title": "Moneo's Last Quiet Counsel",
        "prose": (
            "Midnight rain taps gently against the high mullioned windows of the dry archive long "
            "after the scribes retire. Moneo lingers beside your cart without a stylus or ledger, "
            "his shoulders bowed by sixty years of carrying a god's secrets. Softly he tells you "
            "everything his spies could still gather: Duncan Idaho has vanished, Siona's boots were "
            "spotted near the Idaho River canyon, and storm clouds are piling thick against the "
            "Shield Wall. In Moneo's unbroken, terrified fidelity you glimpse the ancient ghost of "
            "Stilgar—and know you are leading your truest friend straight to his grave."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_moneo",
        "ally_npc": "char_stilgar",
        "graph_x": 4170,
        "graph_y": 420,
        "options": [
            {
                "text": "Order Moneo to stay behind in Onn and spare his life from the river crossing.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Moneo lifts his gray head with quiet Atreides pride and refuses your "
                            "mercy—swearing his place is beside your cart until sand claims them "
                            "both. At dawn, the Royal Road procession moves."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Sensing your rare hesitation, Moneo urges you to cancel the Tuono ride "
                            "altogether—yet word of your looming departure has already placed Duncan "
                            "and Siona high above the wet gorge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stilgar's shade nods inside your memory: a true servant chooses his "
                            "own death with clear eyes. Side by side in silent peace, you prepare "
                            "the bridal caravan for Tuono."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Confirm his darkest suspicion plainly: Siona waits at the bridge, and she must succeed.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "A single tear tracks down Moneo's lined cheek—not from fear, but from "
                            "fierce paternal pride that his daughter finishes the Golden Path. "
                            "Above the foaming canyon, Duncan checks the rain."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo's knees nearly buckle under the blunt weight of your farewell, "
                            "yet he straightens his uniform tunic and vows to keep Hwi smiling all "
                            "the way down the Royal Road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Telling Moneo the naked truth dissolves thirty years of fearful distance "
                            "between master and majordomo. Calm as old Fremen marching to water-debt, "
                            "you ride toward Duncan's cliffside ambush."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Thank Moneo in the archaic tongue of Sietch Tabr for bearing three generations of silence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Fremen_Empire",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Hearing the forgotten water-blessing of Stilgar's sietch brings an "
                            "unearthly serenity to Moneo's tired face; every terror of the Worm melts "
                            "away before dawn calls the Royal Road caravan."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo bows so low his brow touches the dry flagstone, whispering that "
                            "only his daughter's wild blood still carries that desert fire—waiting "
                            "now beside Duncan above the roaring river."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even Stilgar's stubborn ghost falls quiet before such earned brotherhood "
                            "between mortal and god. When morning mist lifts over Onn, Moneo walks "
                            "tall beside your humming Royal Cart."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Entrust Moneo with sealed orders disbanding the Fish Speaker high priesthood if you fall.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Moneo dispatches six trusted riders to distant garrisons before sunrise "
                            "so no Church of the Divided God can hijack your death. Up on the cliff, "
                            "Duncan watches your convoy roll."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Senior Fish Speaker matrons intercept one courier at the palace gate, "
                            "murmuring angrily as your wedding train forms along the glistening "
                            "basalt stones of the Royal Road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo marvelled for decades at how firmly you held the reins; now he "
                            "watches you cut the harness cleanly right before entering Duncan "
                            "Idaho's crosshairs above the canyon."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_stolen_journals_seal",
        "title": "Sealing the Vault of Dar-es-Balat",
        "prose": (
            "Forty meters beneath the windless sand of Dar-es-Balat, your small pink hands lower the "
            "final ridulian crystal spools into a silent Ixian no-vault built to outlast ten thousand "
            "years of shifting dunes. Every bitter aphorism, every grief for Chani and Ghanima, and "
            "every private letter addressed to future Bene Gesserit archaeologists lies etched inside "
            "those glowing prisms. Lady Jessica's remembered voice asks whether you leave humanity a "
            "clear beacon for wisdom—or a mirror sharp enough to cut every future prophet who tries "
            "to claim your mantle."
        ),
        "primary_axis": "Prescience_Humility",
        "secondary_axis": "Golden_Path",
        "focal_npc": "char_jessica",
        "ally_npc": "char_moneo",
        "graph_x": 4170,
        "graph_y": 570,
        "options": [
            {
                "text": "Address the final crystal directly to future Bene Gesserit scholars with unvarnished honesty.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "You confess every terror and every compromise without imperial vanity, "
                            "trusting some distant Reverend Mother to read true. Ascending back to "
                            "sunlight, you join the Royal Road procession."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica's inner voice warns that even truthful archives can be twisted "
                            "into scripture by desperate minds. Sealing the heavy hatch shut, you "
                            "sense Duncan taking watch above the Idaho gorge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Moneo seals the outer stone shaft while sensing this crystal library is "
                            "your true monument—not any bronze statue in Onn. Morning mist welcomes "
                            "your bridal caravan onto the highway."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Etch a fierce warning against every oracle and messiah, daring the future to stay free.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your stylus carves acid irony into the crystal lattice: never again "
                            "hand human destiny to heroes, priests, or prescient calculators. Above "
                            "the canyon rapids, Duncan levels his cold binoculars."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The harsh diatribe makes Moneo flinch as the plasteel lid locks tight "
                            "over Dar-es-Balat. Emerging into damp twilight, you board the armored "
                            "cart waiting on the Royal Road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "By mocking your own godhood in indestructible crystal, you plant a "
                            "time-delayed solvent beneath every future church. Miles ahead, Siona "
                            "and Duncan ready their ambush above the water."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Seal the secret coordinates of Sietch Tabr's hidden spice hoard beside your confessions.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Buried inside the crystal cipher waits enough melange to sustain free "
                            "worlds while new sandworms grow from your dust. The vault shuts softly "
                            "before your wedding train takes the road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo fears greedy houses will butcher one another hunting your hidden "
                            "vault the hour you fall. Leaving the sand undisturbed, you turn toward "
                            "the canyon where Duncan keeps watch."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Linking Sietch Tabr's desert storehouse to Dar-es-Balat's silent library "
                            "binds Paul's beginning to your ending in one clean circle. Dawn lights "
                            "the wet basalt of the Royal Road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Leave one blank crystal beside the journals for whatever unpredicted age follows you.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "An empty prism untouched by royal prophecy honors Count Fenring's old "
                            "blind spot and Siona's unseen heirs alike. Satisfied at last, you "
                            "ascend to meet Duncan's watch above the gorge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Jessica's ancestral voice murmurs in startled tenderness at your final "
                            "gesture of humility before dust drifts across the hidden hatch. Ahead "
                            "waits Hwi Noree along the Royal Road."
                        ),
                        "next": "b4_royal_road_procession",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Refusing to write history's final paragraph lifts three thousand years "
                            "of stone off your shoulders. Out above the foaming river, Duncan Idaho "
                            "spots the distant gleam of your canopy."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_royal_road_procession",
        "title": "The Royal Road Toward Tuono",
        "prose": (
            "Silver morning mist curls over the dark basalt flagstones of the Royal Road as your "
            "armored bridal caravan descends from Onn toward Tuono Village. Inside the forward "
            "carriage rides Hwi Noree in plain ivory silk, her hands folded in serene courage; "
            "Moneo strides beside your humming Royal Cart watching every crag and cloudbank with "
            "quiet vigilance. Ahead, the granite canyon of the Idaho River opens three hundred "
            "meters deep beneath a slender steel suspension span. Cold river spray drifts upward "
            "on the wind, smelling sharply of wet iron and the exact hour of your release."
        ),
        "primary_axis": "Tyranny_Scattering",
        "secondary_axis": "Jihad_Restraint",
        "focal_npc": "char_hwi",
        "ally_npc": "char_moneo",
        "graph_x": 4250,
        "graph_y": 420,
        "options": [
            {
                "text": "Dismiss the trailing Fish Speaker escort so only Hwi, Moneo, and you cross the span.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your blue-cloaked guards halt reluctantly at the northern milepost, "
                            "stripping away the last shield between you and destiny. Your cart glides "
                            "unprotected onto the vibrating bridge approach."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Sending the legion back alarms Moneo instantly—and confirms for Duncan "
                            "Idaho, crouched among wet ferns high on the cliff rim, that the Tyrant "
                            "has walked willingly into the kill-box."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi reads your silent gesture without a flicker of fear, stepping out "
                            "to ride directly beside your gray flank as the canyon wind rises around "
                            "the bridge cables."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Halt beside the milepost to offer Hwi one final chance to remain safely behind in Onn.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Hwi lays her warm fingertips near your dry rim and whispers that she "
                            "will not leave you alone at the river—while above the misty gorge, "
                            "Duncan spots her pale cloak and freezes."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your gentle plea fills Hwi's dark eyes with luminous resolve; she steps "
                            "into the open bridal cart beside Moneo as your wheels roll smoothly "
                            "toward the trembling steel span."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even Moneo turns his face away to hide tears at the impossible tenderness "
                            "between monster and bride, never noticing binoculars glinting high "
                            "among the rain-drenched cliff pines."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Keep heavy armored outriders on point, testing whether Siona's rebels possess true nerve.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Armored scout cars sweep the bridgeheads and find nothing—blinded by "
                            "Siona's unseen blood—before clearing the deck for your Royal Cart to "
                            "roll straight out over white water."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Up on the wet ledge, the extra Fish Speaker armor convinces Duncan "
                            "they have only one split-second window to shear the anchor cables "
                            "before reinforcements seal the gorge."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even surrounded by steel and discipline, your oracle hits a wall of "
                            "velvet blackness at the bridge's center—exhilarating proof that the "
                            "canyon ahead belongs to pure surprise."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Sing an old desert travel song softly to Hwi and Moneo as storm mist shrouds the gorge.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "The dry Fremen melody drifts upward on the canyon updraft, catching "
                            "Duncan's astonished ears atop the cliff like a ghost from Sietch Tabr "
                            "just as your convoy nears the span."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo joins the final refrain in a cracked, proud baritone while Hwi "
                            "smiles through cold mist—the three of you gliding together onto the "
                            "high deck above foaming rapids."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hearing a monster celebrate the dry desert while rolling toward lethal "
                            "water shakes Duncan's certainty on the ridge even as Siona grips "
                            "Nayla's shoulder to steady the lasgun."
                        ),
                        "next": "b4_duncan_bridge_watch",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # SPOOL: spool_b4_act3_climax (first 5 of 6 encounters)
    # =========================================================================
    {
        "enc_id": "b4_duncan_bridge_watch",
        "title": "Watch Above the Idaho Gorge",
        "prose": (
            "\"At the edge of the abyss, every assassin discovers whether he fights for freedom "
            "or merely for revenge.\" — Chronicles of the Tuono Crossing.\n\n"
            "Crouched among dripping highland ferns three hundred meters above the roaring Idaho "
            "River, Duncan Idaho sights down the misty gorge through rain-streaked field glasses. "
            "Beside him, Siona checks the heavy power pack of Nayla's military lasgun, her brown "
            "eyes hard as flint. Far below, white rapids shatter across jagged black basalt—instant "
            "agony to any sandworm's body. When your golden Royal Cart rounds the basalt switchback, "
            "Duncan goes rigid with shock: riding peacefully beside Moneo sits Hwi Noree."
        ),
        "primary_axis": "Tyranny_Scattering",
        "secondary_axis": "Bene_Gesserit_Autonomy",
        "focal_npc": "char_duncan",
        "ally_npc": "char_siona",
        "graph_x": 4360,
        "graph_y": 0,
        "options": [
            {
                "text": "Let Duncan wrestle his grief for Hwi without interference as your cart enters the span.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan's knuckles bleach white around the binoculars as Siona hisses "
                            "that one woman's life cannot outweigh ten thousand worlds. Unable to "
                            "halt fate, he watches your cart meet the cables."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Grief tears at Duncan's throat until he lunges toward Nayla's firing "
                            "tripod—only for Siona's cold crysknife to check his stride while your "
                            "wheels roll steadily onto the bridge deck."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Duncan suddenly comprehends why you brought Hwi onto an unguarded bridge: "
                            "not as a shield, but because even a tyrant refuses to die untouched by "
                            "love. The caravan enters the span."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Hold your royal canopy raised high so Siona sees Moneo standing beside you clearly.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Through the mist Siona recognizes her father's straight silver posture "
                            "beside your flank and bites her lip till blood tastes sharp—yet refuses "
                            "to lower Nayla's barrel as you approach."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Seeing Moneo exposed alongside Hwi ignites fierce guilt between the "
                            "two rebels on the cliff, fracturing their clean hatred into trembling "
                            "tragedy as your armored cart reaches the span."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Neither Siona nor Duncan understands how calmly Moneo met his fate "
                            "before sunrise; both brace against the wet granite as the Royal Cart "
                            "glides onto the singing steel bridge."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Slow the Royal Cart at the cliff bend to test whether Nayla's fanaticism overrides Duncan.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Tyranny_Scattering",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Nayla's serene, terrible smile never wavers as she sights cleanly on "
                            "the northern anchorage pin, deaf to Duncan's hoarse protest. Your cart "
                            "resumes its measured climb onto the bridge."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan catches the ecstatic gleam in Nayla's eye and shudders, realizing "
                            "your own creature holds the trigger of your death. He grips the wet "
                            "ledge as your carriage enters the span."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona feels the chilly weight of Nayla's unblinking obedience and vows "
                            "silently to smash the Fish Speaker priesthood the moment the cables "
                            "fall. Below, your cart rolls onto iron."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Turn your face briefly toward the blind mist on the cliff and greet the unseen future.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Even through three hundred meters of drizzle, Siona feels your blind, "
                            "smiling gaze sweep past her hiding place without locking on—a wordless "
                            "salute from dying prophecy to free humanity."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan swears under his breath, convinced your prescience has pierced "
                            "their ambush anyway, and grabs Siona's arm—only for her to point calmly "
                            "as your unguarded cart enters the bridge."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "That single tranquil glance strips away the final vanity of empire; "
                            "for the first time in three millennia, you roll forward wholly unable "
                            "to foresee the next ten heartbeats."
                        ),
                        "next": "b4_bridge_approach",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_bridge_approach",
        "title": "The Span Above Foaming Water",
        "prose": (
            "Steel suspension cables hum in the canyon gale as your Royal Cart rolls smoothly onto "
            "the narrow deck suspended high above the white roar of the Idaho River. Halfway across, "
            "your prescient sense drops into total velvet silence—Siona's invisible shield wrapping "
            "this final moment in terrifying, liberating surprise. Beside your gray ribcage, Hwi "
            "Noree smiles peacefully through cold river spray while Moneo stiffens, catching a "
            "sharp flash of glass high on the northern cliff rim. His hand flies toward the cart's "
            "emergency reverse lever half a heartbeat before the sky splits red."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Prescience_Humility",
        "focal_npc": "char_moneo",
        "ally_npc": "char_hwi",
        "graph_x": 4440,
        "graph_y": 0,
        "options": [
            {
                "text": "Stay Moneo's hand from the reverse lever and let the hidden sniper take her shot.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your small pink hand closes gently over Moneo's trembling wrist; he "
                            "looks into your ancient eyes, understands everything, and lets go. High "
                            "on the cliff, Siona whispers the killing word to Nayla."
                        ),
                        "next": "b4_nayla_lasgun_cut",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Before Moneo can even draw breath, an unbearable white-red flash tears "
                            "through the support strut ahead and the bridge deck drops straight out "
                            "from beneath your iron wheels."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi watches your quiet nod to Moneo and clasps her hands in serene "
                            "acceptance rather than panic. Across the misty gorge, Nayla's trigger "
                            "finger tightens in ecstatic silence."
                        ),
                        "next": "b4_nayla_lasgun_cut",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Coil your armored bulk protectively around Hwi Noree as the northern cables groan.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Instinct older than prophecy throws your massive flanks between Hwi "
                            "and the whistling canyon air just as the sheared suspension deck peels "
                            "loose and tumbles toward the boiling white rapids."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your sudden defensive shift throws the Royal Cart sideways against the "
                            "guardrail, drawing a shocked gasp from Moneo right as Nayla's crimson "
                            "beam erupts from the pine-shadowed rim."
                        ),
                        "next": "b4_nayla_lasgun_cut",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hwi presses her cheek briefly against your burning dry hide, thanking "
                            "the mortal boy inside the god as fractured steel gives way beneath "
                            "you into screaming river mist."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Trigger the Royal Cart's emergency suspensors to test whether the Worm still chooses survival.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "gate_axis": "Prescience_Humility",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "The Ixian engines whine furiously, reversing half a meter before a "
                            "blinding lasgun arc slices straight through the forward cables—proving "
                            "Nayla's beam is swifter than royal reflex."
                        ),
                        "next": "b4_nayla_lasgun_cut",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Your desperate thrust slams the rear axle into an exploding anchorage "
                            "bolt, hurling cart, bride, and majordomo straight off the buckling span "
                            "into the canyon's churning foam."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even as the Worm fights to preserve eternal peace, Siona's blind spot "
                            "deprives your reflexes of their old half-second edge. Above the gorge, "
                            "Nayla unleashes crimson fire."
                        ),
                        "next": "b4_nayla_lasgun_cut",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Whisper a final blessing to Moneo and Hwi and embrace the unpredicted abyss gladly.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "gate_axis": "Golden_Path",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Your quiet Fremen farewell hangs clear above the wind as crimson light "
                            "severs the main span and gravity releases you at last from three "
                            "thousand years of waking vigil."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo salutes once with proud wet eyes while Hwi smiles calmly beside "
                            "your cowl, the three of you meeting Nayla's blinding beam without a "
                            "single word of accusation."
                        ),
                        "next": "b4_nayla_lasgun_cut",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Stepping freely into unmapped darkness you cannot chart heals the final "
                            "scar of Muad'Dib's prescient cage just as fractured iron drops away "
                            "into the boiling canyon current."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_nayla_lasgun_cut",
        "title": "Nayla's Lasgun Shears the Span",
        "prose": (
            "Siona whispers one dry syllable into the canyon wind, and Nayla's heavy lasgun erupts "
            "in a searing white-crimson bar across the northern suspension pins. Superheated steel "
            "sprays into the mist like exploding stars. One by one the great braided cables whip "
            "apart with cannon cracks; the basalt roadway groans, buckles, and peels away from the "
            "cliff wall. Beside the tripod, Duncan Idaho screams Hwi's name in raw agony as the "
            "bridal carriage tilts toward empty air—while Nayla drops to her knees weeping in "
            "blissful ecstasy, believing she has served the Divided God with her trigger."
        ),
        "primary_axis": "Jihad_Restraint",
        "secondary_axis": "Tyranny_Scattering",
        "focal_npc": "char_siona",
        "ally_npc": "char_duncan",
        "graph_x": 4510,
        "graph_y": -90,
        "options": [
            {
                "text": "Watch Nayla's ecstatic face from the falling deck and accept the irony of fanaticism.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Only absolute obedience could overcome three thousand years of terror "
                            "long enough to kill a god. As the steel span shears completely loose, "
                            "water rushes upward to claim your flesh."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan whirls in roaring fury and cuts Nayla down before her prayer "
                            "finishes, refusing to let blind worship outlive Hwi Noree. Beneath him, "
                            "your cart plunges into the rapids."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona shudders at Nayla's blissful tears, seeing in that instant how "
                            "dangerous a Fish Speaker theocracy could become once you fall—just as "
                            "the shattered bridge drops into mist."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Cry out Duncan's name across the chasm so his fury turns toward protecting Siona.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Your echoing bass carries through snapping iron straight into Duncan's "
                            "bones, anchoring him to the living future rather than futile despair "
                            "as the foaming canyon swallows your cart."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan answers with a raw curse of hatred for dragging Hwi into your "
                            "grand machine, already scrambling down wet scree as the fractured "
                            "roadway pitches you into burning white water."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona catches the deliberate partnership hidden inside your dying shout "
                            "and grips Duncan's trembling shoulder as white plumes of steam erupt "
                            "far below in the Idaho gorge."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Twist your colossal weight off the carriage axis to throw Moneo and Hwi clear of iron.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Using every ounce of ancient muscle, you deflect a tumbling steel "
                            "girder away from Hwi's falling form even as your own unprotected flanks "
                            "strike the roaring, acid-cold current below."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Gravity mocks even a sandworm's power; broken masonry tears loose "
                            "across the canyon air while Moneo shouts your name one last time "
                            "before the foaming torrent engulfs you all."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Siona witnesses from the cliff that the monster chose mercy in midair "
                            "rather than clinging to the railing, shattering her final illusion "
                            "as the river explodes in cinnamon steam."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Command your outer sandtrout skin to loosen its bond even before touching the river.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Tens of thousands of leathery sandtrout stir awake along your falling "
                            "segments, preparing to flee toward dry sand the instant water breaks "
                            "your royal shell in the gorge below."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Premature separation floods your nerves with blinding ancestral fire "
                            "while wind screams past your cowl, hurling you half-blind into the "
                            "jagged boulders and boiling white water."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Releasing your symbiosis willingly ensures every escaping sandtrout "
                            "carries a lucid pearl of desert memory instead of terrified panic "
                            "as the roaring Idaho River closes overhead."
                        ),
                        "next": "b4_river_plunge_agony",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_river_plunge_agony",
        "title": "The Plunge Into Burning Water",
        "prose": (
            "The fractured steel deck drops away into screaming mist, hurling Moneo, Hwi Noree, "
            "and seven tons of armored God Emperor into the boiling white torrent of the Idaho "
            "River. Cold liquid hits your sandtrout hide like molten glass; roaring pillars of "
            "cinnamon-blue steam explode upward from every blistering seam as your great body "
            "begins to dissolve. Through the blinding froth, Moneo passes with a quiet, completed "
            "smile and Hwi's pale hand reaches once toward your face—while ten thousand ancestral "
            "ghosts hurl themselves against the cracking walls of your mind."
        ),
        "primary_axis": "Ecology_Spice",
        "secondary_axis": "Ancestral_Self",
        "focal_npc": "char_hwi",
        "ally_npc": "char_moneo",
        "graph_x": 4580,
        "graph_y": 0,
        "options": [
            {
                "text": "Anchor your fracturing mind to Harum's calm treaty so Abomination never rides your dust.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Baron Harkonnen and ancient conquerors howl inside the boiling dark, "
                            "yet your iron will slams the inner door shut before rolling your "
                            "smoking torso onto the slick gravel bank."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "White-hot water sears away half your neural discipline, letting wild "
                            "ancestral laughter crackle through your throat as the river current "
                            "heaves your melting bulk against gray boulders."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Holding your sovereign human self intact through acid agony lets you "
                            "imprint quiet desert patience—not madness—into the fleeing sandtrout "
                            "as you drag yourself onto wet river stone."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Reach through boiling spray to lift Hwi Noree clear of the crushing current first.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Ignoring the fire eating your flanks, you scoop Hwi's fragile frame "
                            "above the foam and heave her toward dry shingle before your ruined "
                            "segments collapse upon the steaming bank."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "The torrent rips Hwi's fingertips from your blistering flipper even as "
                            "falling stonework strikes Moneo upstream, washing your broken, smoking "
                            "body alone onto the dark gravel shore."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Spending your final burst of physical strength on mortal tenderness "
                            "breaks the last cold shell of the Tyrant; clouds of sweet melange "
                            "steam trail you onto the wet stones."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Burst your outer sandtrout lattice wide open so thousands race southward toward dry earth.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Waves of flat, glistening sandtrout peel off your steaming flanks and "
                            "burrow furiously beyond the wet clay toward the dry Sareer—the first "
                            "seed of reborn Shai-Hulud—as you crawl ashore."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Too much river water floods the ruptured seams, scorching hundreds of "
                            "escaping vectors into gray smoke before the current tosses your "
                            "shrunken human frame onto gravel."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Every sandtrout fleeing the burning river steals back a drop of wet "
                            "Rakis to lock beneath bedrock; centuries of desert return begin as "
                            "you settle smoking upon the shore."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Surrender the agony to the ancestral multitude and let ancient fury surge unchecked.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": 0.25,
                "gate_cmp": "LTE",
                "reactions": [
                    {
                        "text": (
                            "Ancient pharaohs, bloody warlords, and Baron Harkonnen's cold malice "
                            "flood through your dissolving nerves in intoxicating thunder, driving "
                            "your smoking wreckage fiercely up onto the gravel bar."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Moneo's memory and Hwi's dying whisper cut straight through the "
                            "clamoring ghosts, pulling your own voice back from the brink of "
                            "Abomination as you wash onto wet pebbles."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Even in the furnace of dissolution, unleashing the inner swarm leaves "
                            "a feverish tremor humming inside the fleeing sandtrout as Duncan and "
                            "Siona scramble down the misty bank."
                        ),
                        "next": "b4_dying_worm_bank",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
    {
        "enc_id": "b4_dying_worm_bank",
        "title": "The Dying Worm on the Gravel Bank",
        "prose": (
            "Clouds of acrid blue-white steam drift off the slick gray pebbles where your ruined "
            "body lies shrunken and smoking beside the Idaho River. Upstream among wet boulders "
            "wait the quiet forms of Moneo and Hwi; down the loose shale scramble Siona Atreides "
            "and Duncan Idaho, weapons lowered before the unbearable stillness of a dying god. "
            "Tiny sandtrout stream steadily out of your crumbling flanks into dry crevices above "
            "the waterline. With your final rasping human breaths, you hold their stunned eyes and "
            "name the last secrets left between empire and eternity."
        ),
        "primary_axis": "Golden_Path",
        "secondary_axis": "Fremen_Empire",
        "focal_npc": "char_siona",
        "ally_npc": "char_duncan",
        "graph_x": 4650,
        "graph_y": 0,
        "options": [
            {
                "text": "Give Siona the key to Sietch Tabr's hidden spice hoard and bid her scatter humanity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "reactions": [
                    {
                        "text": (
                            "Siona kneels beside your steaming face, tears cutting tracks through "
                            "soot as she accepts the burden of an unpredicted galaxy. One final "
                            "breath carries you to the Golden Path's reckoning."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan interrupts fiercely, swearing neither hoard nor prophecy will "
                            "enslave them again—yet Siona silences him with a quiet gesture, "
                            "drinking in your final testament as eternity opens."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Hearing a tyrant entrust his greatest secret to his own assassin "
                            "breaks the last knot of hatred inside Siona's chest, leaving both "
                            "rebels poised at history's true threshold."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Warn Duncan and Siona to dismantle the Fish Speaker throne before priests claim your corpse.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "reactions": [
                    {
                        "text": (
                            "Duncan nods grimly, sheathing his crysknife over a solemn oath never "
                            "to permit another Qizarate or Divided God to crown itself above your "
                            "ashes. The final reckoning gathers."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Already distant horn-blasts echo down the Royal Road as Fish Speaker "
                            "patrols converge on the ruined bridge, forcing rebel and dying emperor "
                            "alike into history's razor verdict."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Your urgent dying warning against your own worship finally convinces "
                            "Duncan Idaho that Paul's son never sought divinity—only a free race "
                            "stubborn enough to refuse every crown forever."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Speak of the sandtrout carrying pearls of your dreaming awareness back beneath Rakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "gate_axis": "Ecology_Spice",
                "gate_threshold": -0.35,
                "gate_cmp": "GTE",
                "reactions": [
                    {
                        "text": (
                            "Siona watches the leathery silver ribbons vanish into sun-warmed dust "
                            "above the gorge, sensing the ancient desert already stirring beneath "
                            "green canals as your last moment arrives."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Duncan grimaces at the promise of new giant worms reclaiming watered "
                            "villages, warning that Famine Times will test human mercy to breaking "
                            "as the reckoning descends."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "In your dry whisper of endless dreaming sand, Siona finally hears the "
                            "living voice of Shai-Hulud—not a dead museum tale, but a wild world "
                            "waking from three millennia of sleep."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "subversive",
                    },
                ],
            },
            {
                "text": "Whisper Hwi Noree's name and ask Duncan to remember the boy who walked Sietch Tabr.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "gate_axis": "Ancestral_Self",
                "gate_threshold": -0.15,
                "gate_cmp": "GTE",
                "secret": True,
                "reactions": [
                    {
                        "text": (
                            "Grief cracks Duncan's stony mask; kneeling beside your shrinking cowl, "
                            "he lays one steady Caladan hand on dry stone in silent farewell as "
                            "three and a half millennia close."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "ascendant",
                    },
                    {
                        "text": (
                            "Siona turns her eyes briefly toward the quiet stones upstream, "
                            "realizing how cruelly love and survival collided on this river before "
                            "the final verdict seals your age."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "contested",
                    },
                    {
                        "text": (
                            "Dying with a mortal woman's name rather than a scripture on your lips "
                            "strips the terrible myth down to one enduring truth: you stayed human "
                            "all the way to the river."
                        ),
                        "next": "b4_golden_path_reckoning",
                        "slope": "subversive",
                    },
                ],
            },
        ],
    },
]
