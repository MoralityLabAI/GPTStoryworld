#!/usr/bin/env python3
"""Book IV (God Emperor of Dune) · Arc 06: Hwi in the Garden, Duncan's Ember & Anteac's Ration Plea.

24 bespoke SweepWeave 0.1.9 encounters (b4_a06_e01 .. b4_a06_e24) spanning:
  - Tier 1 (e01-e08): Hwi Noree speaking in the Citadel dry garden to the nine-year-old boy inside four tons of sandtrout.
  - Tier 2 (e09-e16): Duncan Idaho's stolen night of warmth with Hwi and the Worm's archaic jealousy.
  - Tier 3 (e17-e24): Reverend Mother Anteac begging for melange rations and the threshold of the Royal Road.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a06_e01",
        "title": "The Dry Terraces Above the Sareer",
        "prose": (
            '"Beware the kindness forged in darkness; a blade announces its edge, while gentleness steals the marrow." '
            "—The Stolen Journals. Sunlight slants across quartz flagstones above the walled Sareer, warming rosemary "
            "and thin date palms nourished by metered trickle-pipes. Hwi Noree walks beside the floating Royal Cart, "
            "her brown eyes resting neither on the colossal segmented bulk nor on the crown of pre-worm flesh, "
            "but on the narrow, ancient face framed within your cowl. Quietly, she asks the boy from Sietch Tabr "
            "what sunlight felt like upon naked shoulders."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Answer in the boy's forgotten cadence, describing red desert dawns before the sandtrout sealed your ribs.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi listens without flinching as your rasping voice softens into a child's desert phrasing; tears gather at her lashes, recognizing the mortal boy still breathing behind four tons of armor.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "The sandtrout membrane along your flanks ripples in sharp protest at the nostalgic ache, forcing Moneo to step backward along the quartz wall before the Worm's sudden tremor breaks loose.",
                        "next": "b4_a06_e10",
                    },
                    {
                        "text": "Even as you speak of Caladan rain and Tabr dunes, you catch the subtle Ixian tilt of Hwi's chin—designed to open locked vaults—and wonder whose grief truly guides the conversation.",
                        "next": "b4_a06_e11",
                    },
                ],
            },
            {
                "text": "Remind her coolly that the boy died at Jacurutu so humanity might outlive its prescient predators.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo exhales in guarded relief as the Imperial iron returns to your tone, yet Hwi merely bows her head, refusing to accept that sacrifice erases the child who paid it.",
                        "next": "b4_a06_e10",
                    },
                    {
                        "text": "Hwi steps closer to the cart's suspensor rail, insisting softly that ghosts do not grieve over cinnamon wind; your cold doctrine shatters against the unbearable honesty in her calm gaze.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "Your stern rehearsal of the Golden Path rings hollow inside your own skull, where Paul and Ghanima murmur in unison that you are arguing with your own buried hunger for touch.",
                        "next": "b4_a06_e09",
                    },
                ],
            },
            {
                "text": "Turn the question onto Moneo's watchful silence, making her weigh the terror your servants bear daily.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo stiffens beneath the archway, his weathered jaw tight with Atreides duty; Hwi studies his tremor with aching tenderness, perceiving how heavy your necessary tyranny lies upon mortal shoulders.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "Moneo answers swiftly that awe is not cowardice, yet his knuckles pale on his baton as Hwi's gentle eyes strip away the polished liturgy protecting the majordomo's bruised heart.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "Deflecting Hwi toward Moneo fails to hide your own longing; she glances back at your curling vestigial arms, quietly naming the loneliness neither majordomo nor Fish Speaker dares acknowledge aloud.",
                        "next": "b4_a06_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Unseal Chani's desert lullaby from your ancestral hoard and share the human warmth locked inside.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's dry-wind cadence flows effortlessly through your throat without waking the inner swarm; Hwi closes her eyes in quiet wonder, standing for one heartbeat beside an unbroken human lineage.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "Ancient Fremen mothers clamor behind Chani's melody, demanding why you bare sietch intimacies to an Ixian ambassador; sweat beads your gray-pink brow as you wrestle the ancestral tide downward.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "Hwi whispers a soft harmony that matches a forgotten Sietch Tabr interval, revealing that Ixian historians studied your Stolen Journals far more deeply than Moneo's counter-intelligence ever reported.",
                        "next": "b4_a06_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e02",
        "title": "Malky's Mirror in Ixian Flesh",
        "prose": (
            "Beneath the dry stone pergola, Hwi Noree turns a sprig of desert lavender between slender fingers. "
            "Every syllable of her diplomacy carries the hidden signature of an Ixian no-globe—a vessel built beyond "
            "your prescient gaze specifically to invert Malky's venomous cynicism into irresistible compassion. "
            "You smell faint machine oil lingering beneath her sandalwood soap. Without raising her voice, Hwi "
            "admits she knows she was fashioned to hurt you where no lasgun can reach, and asks why you "
            "still keep her beside the cart."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_hwi",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Acknowledge the no-globe trap plainly and welcome her as the first true surprise in three millennia.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A shy, unguarded warmth lights Hwi's eyes as she hears genuine gratitude rather than suspicion; the Ixian ambush collapses into something far rarer—a shared astonishment outside oracle sight.",
                        "next": "b4_a06_e10",
                    },
                    {
                        "text": "Hwi shakes her head sadly, warning that welcoming a weapon does not blunt its edge; she fears her very presence tempts you away from the stern vigilance your peace requires.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "In praising the Ixian no-globe aloud, you inadvertently alert their hidden embassy listeners that their shielding holds even against the God Emperor's sharpest waking deductions.",
                        "next": "b4_a06_e12",
                    },
                ],
            },
            {
                "text": "Dissect her Ixian conditioning point by point, proving no designer can outmaneuver an Atreides sovereign.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clinical inventory of her voice pitch, kindness reflexes, and Malky's inverted genome lands with surgical force, confirming that every Ixian gambit rests inside your tolerant palm.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "Hwi does not defend herself; instead she endures your cold autopsy with quiet dignity until your own voice falters, shamed by striking someone who refuses to strike back.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "Listing every crafted virtue exposes an uncomfortable irony: the Ixians needed no hypnotic hooks at all, because genuine goodness proved infinitely deadlier to a lonely tyrant than deceit.",
                        "next": "b4_a06_e10",
                    },
                ],
            },
            {
                "text": "Ask what she truly thinks of her uncle Malky, testing whether pity binds her to Ixian schemes.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi speaks of Malky with sorrowful clarity, calling him a clever man hollowed out by mockery; her transparent loyalty shifts unmistakably away from Ixian machinations toward living conscience.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "Her refusal to hate her cynical uncle sparks an irritated hiss across your sandtrout scales; mercy extended to conspirators feels dangerously close to the softness that destroys empires.",
                        "next": "b4_a06_e10",
                    },
                    {
                        "text": "Beneath Hwi's gentle defense of Malky's ruined spirit lies a chilling deduction: she already suspects the Ixian envoy sits imprisoned beneath your Citadel, awaiting your silent sentence.",
                        "next": "b4_a06_e11",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the sub-vocal cadence of her Ixian tutors and infer the exact architecture of their no-globe.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "From three subtle breathing habits and her phrasing of spatial distance, your Mentat lattice reconstructs the no-globe's shielding geometry—proving Ix can soon hide entire worlds from prescient hunters.",
                        "next": "b4_a06_e10",
                    },
                    {
                        "text": "Hwi notices your pupils narrowing into analytical stillness and steps half a pace back, bruised that even in a sunlit garden your mind reduces a breathing soul to equations.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "The probability tree snaps shut with a startling revelation: Ix did not build the no-globe merely to conceal Hwi's birth, but to test whether your empire can survive mechanical blindness.",
                        "next": "b4_a06_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e03",
        "title": "Four Tons of Living Armor",
        "prose": (
            "Dry pomegranate blossoms scatter across the terrace as Hwi pauses beside the humming suspensor chassis. "
            "With startling simplicity, she extends one bare hand and rests her fingertips against the gray-pink "
            "sandtrout membrane below your shoulder cowl. Microscopic cilia hiss softly against the faint sweat of "
            "her palm, recoiling from mortal moisture while your human nerves flare with a forgotten shock of warmth. "
            "Ten paces off, Moneo freezes mid-stride, whispering a breathless prayer against the waking Worm."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Command the sandtrout colony to stay quiescent and allow her palm to rest against your pulse.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "By sheer somatic discipline you quiet the burning itch of her skin's moisture; Hwi feels the slow, colossal heartbeat beneath the scales and smiles through sudden, unbidden tears.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "A sharp blister of water-pain darts beneath your collarbones, forcing a low hiss through your teeth; Hwi snatches her fingers away in horrified apology while Moneo rushes forward.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "Enduring the tiny sting proves more dangerous than a blade: Moneo sees you tolerate water-touch from an outsider and silently revises every contingency plan for your sudden mortality.",
                        "next": "b4_a06_e13",
                    },
                ],
            },
            {
                "text": "Recoil down the terrace in a dry thunder of rolling weight, warning her that moisture burns like acid.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Royal Cart glides three meters backward with crisp mechanical grace; Moneo relaxes marginally as proper imperial distance returns between the God Emperor's chemistry and mortal flesh.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "Your abrupt retreat cracks a ceramic planter beneath the rear cowling, scattering dry soil across Hwi's hem and exposing how little separates your serenity from the blind desert predator.",
                        "next": "b4_a06_e13",
                    },
                    {
                        "text": "Hwi gazes at the faint blister fading on your collar ridge, realizing in silent dread that the greatest tyrant in human history can be brought low by a summer rainstorm.",
                        "next": "b4_a06_e11",
                    },
                ],
            },
            {
                "text": "Wave Moneo away and explain how thousands of sandtrout preserve the last true desert upon green Rakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo obeys with a tight bow, leaving Hwi to marvel as you describe the sleepers waiting in your flesh to reclaim Rakis for Shai-Hulud after your death.",
                        "next": "b4_a06_e13",
                    },
                    {
                        "text": "Hwi shivers at the vast ecological calculus, asking why a living world must wither back into scorching erg simply to teach humankind the discipline of scarcity.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "Speaking of your death releasing sandtrout back into the dunes lets slip an unspoken promise—that you intend for this four-ton prison to break open on a chosen day.",
                        "next": "b4_a06_e12",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune your sandtrout hide to dry-erg equilibrium, letting her feel the desert's living silence safely.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Your living skin seals its outer pores into cool, dry satin, absorbing neither sweat nor shock; Hwi rests both palms against your flank, weeping softly for the beauty inside the monster.",
                        "next": "b4_a06_e11",
                    },
                    {
                        "text": "Deep beneath your ribs, the ancestral Maker stirs against the unfamiliar gentleness, sending a sub-audible rumble through the flagstones that rattles every bronze lantern along the terrace.",
                        "next": "b4_a06_e13",
                    },
                    {
                        "text": "Moneo watches from the colonnade in stunned disbelief, realizing that the sandtrout symbiosis itself responds to Hwi's calm pulse—an intimacy no Fish Speaker ritual has ever achieved.",
                        "next": "b4_a06_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e04",
        "title": "The Boy Who Remembered Ghanima",
        "prose": (
            '"Twinship is the cruelest apprenticeship for godhood: you learn how whole a voice can be just before '
            'eternity splits you in half." —Dar-es-Balat Archive. Sunlight cools along the western parapet as Hwi '
            "sets two dry figs beside a sandstone bench. Gently, without the priesterly awe that walls you off from "
            "mortals, she asks about Ghanima—the sister who chose flesh, children, and a grave while you stepped "
            "into the sandtrout fire. Inside your skull, three thousand years of laughter surge toward your lips."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_chani",
        "options": [
            {
                "text": "Speak of Ghanima's fierce humor and her quiet bargain with Harq al-Ada to keep humanity anchored.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your voice warms with brotherly pride as Ghanima's sharp wit fills the garden; Hwi folds her hands over her heart, honoring the mortal twin whose blood still walks in Moneo and Siona.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "Naming Farad'n stirs an old, sharp envy among the inner Atreides memories—the ghosts of men who held wives and grew gray while you turned slowly into stone and spice.",
                        "next": "b4_a06_e13",
                    },
                    {
                        "text": "Hwi notices that you speak of Ghanima's descendants with clinical pride yet soften whenever you recall her childhood voice, betraying how completely your grief froze at age nine.",
                        "next": "b4_a06_e14",
                    },
                ],
            },
            {
                "text": "Close the subject with harsh finality, declaring that a God Emperor cannot afford nostalgic sisters.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The stern snap of your tone seals the ancestral corridor before sorrow can leak through, reminding Hwi that the architect of the Golden Path cannot indulge ordinary bereavement.",
                        "next": "b4_a06_e13",
                    },
                    {
                        "text": "Hwi does not flinch from your harshness; she lays one fig quietly upon the cart's brass ledge and whispers that denying your sister only makes the desert inside you colder.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "Inside Other Memory, Paul Muad'Dib laughs bitterly at your austere mask, reminding you that he too tried to armor himself against love until Chani's death broke his sight.",
                        "next": "b4_a06_e12",
                    },
                ],
            },
            {
                "text": "Confess that you drew lots in spirit with Ghanima and still envy the grave she earned.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi's breath catches at the raw confession of mortal fatigue; she stays silently beside your shadowed face until the desert stars emerge above the Sareer wall.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "Admitting envy of a quiet grave unsettles the inner council led by Harum, whose ancient pharaonic sternness warns that weary tyrants invite premature knives before the Path matures.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "Hearing you envy mortality plants an agonizing seed in Hwi's gentle mind: if you long for rest, then helping you survive may be crueler than witnessing your end.",
                        "next": "b4_a06_e13",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Let Ghanima's own remembered cadence speak softly through your council to bless Hwi's courage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Guided by Harum's inner treaty, Ghanima's bright, fearless tone rings cleanly from your cowl without risking Abomination; Hwi bows in radiant awe, sensing the sister who loved you whole.",
                        "next": "b4_a06_e12",
                    },
                    {
                        "text": "Baron Harkonnen's buried shadow claws briefly at the edge of the memory-chorus, forcing you to slam the inner gate shut with a gasp that leaves Hwi trembling for your pain.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "Ghanima's echoed warning carries an unexpected barb aimed straight at you: she tells Hwi that her twin brother only reveals his heart when he already hears the bridge cables singing.",
                        "next": "b4_a06_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e05",
        "title": "Moneo's Quiet Warning at the Fountain",
        "prose": (
            "While Hwi lingers beside the dry stone basin scattering crushed barley for pale desert finches, "
            "Moneo steps quietly into the shadow of your Royal Cart. His hands clasp tightly behind his back, "
            "yet you read the rapid pulse beneath his collar and the salt-scent of an old soldier's dread. "
            "In a murmur pitched below the dry wind, your majordomo warns that the Fish Speakers whisper of "
            "softness—and that an Emperor in love forgets how swiftly rebels read a tremor."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Praise Moneo's fearless candor and remind him that loving Hwi sharpens rather than dulls your sight.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo lowers his gaze in austere gratitude, steadied by the proof that your mind still weighs every court rumor while keeping room for one clean human anchor.",
                        "next": "b4_a06_e13",
                    },
                    {
                        "text": "Your majordomo's jaw remains locked; he mutters that thirty generations of Atreides stewards died learning how quickly affection blinds sovereigns to blades hidden behind silk.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "Across the courtyard, Hwi glances up from the finches with knowing sorrow, having lip-read Moneo's tense shoulders and grasped how fiercely your own household fears her warmth.",
                        "next": "b4_a06_e15",
                    },
                ],
            },
            {
                "text": "Let the Worm's dry hiss rasp beneath your ribs to test whether Moneo's courage still holds firm.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo turns bone-pale yet refuses to retreat a single centimeter, meeting your glowing spice-blue glare until the Worm subsides—proving why you trust his blood above armies.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "The sudden wave of cinnamon heat scatters the finches in a panicked clatter; Hwi turns sharply, her eyes widening with grief as she sees the Predator you unleash upon loyal friends.",
                        "next": "b4_a06_e15",
                    },
                    {
                        "text": "Testing Moneo's nerve achieves the opposite of reassurance: his trembling breath confirms he is already hiding something about Siona and the new Duncan ghola in the west wing.",
                        "next": "b4_a06_e13",
                    },
                ],
            },
            {
                "text": "Ask Moneo bluntly whether he fears Hwi's gentleness or dreads what Duncan Idaho sees in her eyes.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo draws a measured breath and concedes that the ghola watches Hwi like a man starving for lost Caladan; bringing the tension into daylight steadies your steward's counsel.",
                        "next": "b4_a06_e15",
                    },
                    {
                        "text": "Your majordomo bristles quietly, insisting that he guards your life rather than gossiping about bedchambers, though the flush along his temples confirms he already doubled night patrols.",
                        "next": "b4_a06_e13",
                    },
                    {
                        "text": "By naming Duncan's longing first, you expose to Moneo that the God Emperor himself watches the ghola with a very mortal, very combustible jealousy.",
                        "next": "b4_a06_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e06",
        "title": "Cadence of the Bene Gesserit Mother",
        "prose": (
            "As Hwi speaks of Ixian glass-gardens and winter stars, her voice carries an unforced musicality "
            "that drops your pulse two beats slower. Instantly, Lady Jessica's ancestral presence rises razor-sharp "
            "inside your Other Memory, cataloging Hwi's relaxed diaphragm, open throat, and absence of Bene Gesserit "
            "micro-tension. 'No Sisterhood register,' Jessica murmurs across three millennia of blood, 'which makes "
            "her infinitely more dangerous—she does not compel your obedience; she makes you volunteer it.'"
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Heed Jessica's clinical warning and anchor your breathing against the disarming rhythm of Hwi's empathy.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Prana-bindu discipline settles your heartbeat into cool equilibrium, honoring Jessica's hard-won craft without turning cruel toward the gentle envoy standing beside the terrace balustrade.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "Your sudden vocal chill registers instantly on Hwi's sensitive face; she pauses mid-sentence, realizing that ghostly mothers inside your mind are grading every word she speaks.",
                        "next": "b4_a06_e15",
                    },
                    {
                        "text": "Jessica's shade whispers a sharper irony as your guard rises: the Bene Gesserit once condemned her for loving Duke Leto, yet here she stands preaching the Sisterhood's ancient frost.",
                        "next": "b4_a06_e16",
                    },
                ],
            },
            {
                "text": "Silence Jessica's voice within your council, insisting that Hwi's compassion transcends Sisterhood manipulation.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Lady Jessica retreats into the quiet gallery of ancestors with a rueful sigh, leaving the garden air clear enough for you to hear Hwi's laughter unadorned by suspicion.",
                        "next": "b4_a06_e15",
                    },
                    {
                        "text": "Banishing your grandmother's caution lets a careless warmth slip into your phrasing; Hwi hears the unguarded ache and steps closer, unaware of the storm gathering around her.",
                        "next": "b4_a06_e16",
                    },
                    {
                        "text": "Even as Jessica withdraws, a chorus of older Reverend Mothers murmurs behind her veil—reminding you that Wallach IX's living envoy will soon test that very same mercy.",
                        "next": "b4_a06_e14",
                    },
                ],
            },
            {
                "text": "Ask Hwi directly whether Bene Gesserit tutors ever tried to shape her voice before Ix sealed her away.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi answers with serene candor that Ix kept the Sisterhood far outside the no-globe walls, fearing Reverend Mothers would poison tenderness into another cold instrument of politics.",
                        "next": "b4_a06_e16",
                    },
                    {
                        "text": "Her artless dismissal of Bene Gesserit craft bristles against Jessica's proud memory, sparking a brief, stinging migraine behind your temples as ancestral voices quarrel for priority.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "Yet Hwi admits her tutors stole old Wallach IX texts on human sympathy—meaning the Sisterhood's forgotten science of love returned to haunt you under an Ixian banner.",
                        "next": "b4_a06_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Sound a delicate, feather-light harmonic across her name to test whether hidden Ixian triggers sleep inside her.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "The micro-harmonic brushes Hwi's nervous system like dry silk and finds zero sleeper commands—only an extraordinary, unguarded sorrow that leaves even Jessica's fierce memory humbled.",
                        "next": "b4_a06_e14",
                    },
                    {
                        "text": "Hwi blinks rapidly against the subtle vocal probe, her hand rising to her throat; she recognizes the ancient trick of Voice and looks at you with heartbreaking disappointment.",
                        "next": "b4_a06_e16",
                    },
                    {
                        "text": "Your harmonic detects no assassin trigger, yet uncovers a deeper tether: Hwi's pulse quickens involuntarily whenever footsteps echo from the training bridge where Duncan Idaho walks.",
                        "next": "b4_a06_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e07",
        "title": "A Song for Water That Cannot Touch Him",
        "prose": (
            "Late afternoon gusts sweep eastward from the green Idaho River gorge, carrying a microscopic veil of "
            "river spray across the Citadel's high terrace. Invisible droplets kiss your exposed brow like burning "
            "sparks, wringing an involuntary twitch from your scarred cheeks. Without a word of fuss, Hwi lifts her "
            "dry linen shawl and shields your face from the damp wind, humming a quiet Ixian water-song while "
            "speaking of rain as mercy rather than poison."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Bow your massive cowl beneath her linen shawl and let the small human kindness shelter your eyes.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry woven flax blocks the stinging mist while Hwi's scent of lavender steadies your breath; for one luminous minute, the last sandworm remembers what it meant to be sheltered.",
                        "next": "b4_a06_e15",
                    },
                    {
                        "text": "The humiliating contrast between four tons of imperial dread and a woman's thin kerchief stirs fierce Fremen pride inside your memory, tightening your jaw beneath the cloth.",
                        "next": "b4_a06_e16",
                    },
                    {
                        "text": "From a lower rampart, Duncan Idaho watches Hwi shielding the Tyrant's face from river mist—and learns with cold clarity exactly what element will finally end your reign.",
                        "next": "b4_a06_e09",
                    },
                ],
            },
            {
                "text": "Tell her of old Arrakis, where true Fremen wept only for the dead and treated rivers as heresy.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your vivid portrait of stillsuits, catchbasins, and Stilgar's austere water-discipline captivates Hwi, who folds her shawl thoughtfully and honors the harsh beauty that forged your people.",
                        "next": "b4_a06_e16",
                    },
                    {
                        "text": "Hwi replies gently that reverence for scarcity need not curse every soft cloud; her quiet pushback exposes how thoroughly your nostalgia glorifies a desert that crushed children.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "Describing Fremen water-rings awakens a bitter laughter in your own mind—for you yourself greened Arrakis to trap humanity in comfort before tearing the comfort back away.",
                        "next": "b4_a06_e15",
                    },
                ],
            },
            {
                "text": "Order the terrace wind-baffles raised at once, sealing the garden behind dry crystal glass.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hydraulic louvers rise smoothly around the stone parapet, cutting off the damp gust and restoring the sterile, cinnamon-dry stillness required by your sandtrout biology.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "The slamming crystal baffles startle Hwi and sever the living scent of the afternoon, leaving both of you boxed inside a museum display of artificial drought.",
                        "next": "b4_a06_e15",
                    },
                    {
                        "text": "Sealing out the mist hides your blistered brow from Fish Speaker eyes, yet Hwi quietly notes how swiftly mechanical walls replace trust whenever discomfort touches your skin.",
                        "next": "b4_a06_e16",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Recall Paul's childhood ocean on Caladan and translate its salt-roar into words Hwi can feel.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "You paint Caladan's green rollers, kelp-scent, and thunderous surf in Paul's unmistakable cadence; Hwi listens entranced, recognizing how deeply the desert worm still loves the sea he cannot touch.",
                        "next": "b4_a06_e15",
                    },
                    {
                        "text": "The oceanic memory swells too vividly, flooding your sensory nerves with phantom brine until your scales hiss in dry agony and Hwi drops her shawl to steady the cart.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "Speaking of Caladan's cold beaches opens an unexpected bridge in Hwi's eyes—for she has already heard those exact sea-cliff stories whispered at twilight by a homesick Duncan Idaho.",
                        "next": "b4_a06_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e08",
        "title": "The Unwritten Vow of the Garden",
        "prose": (
            "Amber dusk drains from the Sareer dunes, turning the dry terrace lanterns to pale gold. "
            "Hwi pauses at the top of the marble stair before returning to the cedar guest wing. Far below "
            "along the bridge-walk, Duncan Idaho paces alone with restless military strides, his dark head lifted "
            "toward the lit garden terrace. Hwi looks back at your immobile silhouette and asks softly whether "
            "even a God Emperor permits himself one unscripted night outside prescience."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Grant her the evening freely without spies or visions, choosing ignorance as a gift of dignity.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi bows deeply, moved beyond words by your deliberate refusal to spy upon her freedom; as she descends the stair, your deliberate blindness feels strangely like grace.",
                        "next": "b4_a06_e16",
                    },
                    {
                        "text": "Closing the prescient eye leaves an immediate, gnawing void behind your ribs; every echoing bootstep from Duncan's bridge-walk sounds louder than artillery in the gathering dark.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "Offering Hwi an unscripted night seals an unspoken bargain neither of you names: you know she will seek warmth where warmth still lives, and you refuse to cage her.",
                        "next": "b4_a06_e10",
                    },
                ],
            },
            {
                "text": "Warn her gently that the Citadel's walls remember every footstep and that gholas carry fragile fire.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi hears the protective ache beneath your veiled warning and nods solemnly, understanding that Duncan's ancient swordmaster pride burns dangerously close to your Fish Speaker guards.",
                        "next": "b4_a06_e09",
                    },
                    {
                        "text": "A flash of quiet defiance crosses Hwi's gentle face; she murmurs that even a fragile fire deserves kindness in a palace built of stone, then turns down the stair.",
                        "next": "b4_a06_e10",
                    },
                    {
                        "text": "Naming Duncan's fire only sharpens Hwi's compassion for the lonely ghola, nudging her feet along the exact corridor your jealous warning hoped to close.",
                        "next": "b4_a06_e16",
                    },
                ],
            },
            {
                "text": "Ask her to stay until moonrise and listen to the desert wind, postponing the lonely night below.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi returns quietly to the stone bench and sits beside your cart until the first moon clears the Sareer ridge, filling the dry air with patient, unhurried stillness.",
                        "next": "b4_a06_e10",
                    },
                    {
                        "text": "Holding her on the terrace cannot arrest the night forever; when she finally leaves with tired eyes, the sudden emptiness around your cart bites twice as deep.",
                        "next": "b4_a06_e16",
                    },
                    {
                        "text": "Below on the bridge-walk, Duncan watches Hwi's lantern linger on your parapet and mistakes her patience for captivity, hardening his resolve to knock upon her cedar door.",
                        "next": "b4_a06_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e09",
        "title": "Lanterns in the Cedar Guest Wing",
        "prose": (
            '"The ghola crossed the west colonnade at third bell without salute or lantern. We held our spears and '
            'awaited Lord Moneo\'s sign." '
            "—Fish Speaker Guard Log, Citadel West. Midnight chills the basalt corridors "
            "outside Hwi Noree's cedar-paneled suite. Duncan Idaho stands before her unlocked lintel, smelling dry "
            "roses and cedar oil, his swordmaster muscles taut against the silent Fish Speaker sentries watching "
            "from the alcoves. Through the stone floor, the distant hum of your Royal Cart vibrates like a pulse."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Order the Fish Speaker captain by silent courier to stand down and leave Duncan's threshold unbarred.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The blue-uniformed sentries melt silently into the stairwells on your subtle command, giving Duncan one unpoliced doorway where mortal choice still breathes inside your Citadel.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "The guard captain obeys with rigid shock, whispering to her lieutenant that the God Emperor permits the ghola liberties no Fish Speaker officer would dare claim.",
                        "next": "b4_a06_e18",
                    },
                    {
                        "text": "Duncan notices the sentries withdrawing too neatly and suspects a cynical breeding trap, stepping across Hwi's threshold with half his heart already coiled for rebellion.",
                        "next": "b4_a06_e19",
                    },
                ],
            },
            {
                "text": "Maintain strict watch in the alcove so Duncan feels the full weight of imperial witness at every step.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Two spear-butts strike the flagstones in crisp reminder of Citadel order; Duncan squares his shoulders with stubborn pride, knowing every heartbeat in this wing answers to the throne.",
                        "next": "b4_a06_e18",
                    },
                    {
                        "text": "Glaring back at the impassive guards inflames Duncan's old Atreides fury; he pushes Hwi's cedar door wider in open contempt, daring the Fish Speakers to draw steel.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Constant surveillance breeds the exact solidarity you sought to deter: seeing Duncan watched like a prize stallion fills Hwi with fierce protective tenderness as she draws him inside.",
                        "next": "b4_a06_e17",
                    },
                ],
            },
            {
                "text": "Send Moneo's calm voice down the hall to summon Duncan back to the barracks before rumors ignite.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo's measured footsteps halt the breach before dawn gossips can spread it through the garrison, though Duncan turns away with bitter fire smoldering behind his eyes.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Duncan snarls an ancient Caladan oath at Moneo's interference, refusing to march like a whipped hound while Hwi appears in the doorway offering quiet peace to both men.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "Interrupting the doorstep encounter merely pushes Duncan toward a secret service balcony two floors higher, teaching him to elude Fish Speaker patrols with Siona's practiced ease.",
                        "next": "b4_a06_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate Duncan's breaking-threshold and let the stolen meeting bleed off his lethal ghola despair.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Your cold Mentat projection confirms that denying Duncan human warmth tonight guarantees a suicidal attack before dawn; letting Hwi soothe him buys crucial weeks for the Golden Path.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "No calculation numbs the primal sting beneath your ribs as the cedar latch clicks shut; your Mentat brain approves the bargain while the buried boy weeps in rage.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Yet the probability tree hides a quiet flaw: warmth does not tame a Duncan Idaho—it reminds him why free humans fight monsters, sharpening his resolve beside Siona.",
                        "next": "b4_a06_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e10",
        "title": "Old Caladan in a Borrowed Century",
        "prose": (
            "Inside Hwi's shuttered salon, two oil lamps cast honeyed ripples across woven silk hangings. "
            "Duncan sits awkwardly on a low Ixian divan, cradling a clay cup of unspiced mint tea as though "
            "it might shatter in his scarred palms. For the first time since emerging from the Tleilaxu axolotl "
            "tanks, he speaks aloud of Duke Leto's hawk banners, wet basalt sea-cliffs, and the horror of "
            "waking three thousand years after every friend turned to dust. Hwi listens without offering platitudes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Let Hwi's patient silence draw out Duncan's homesickness, honoring the vanished world both of you still carry.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's shoulders finally drop as he describes Caladan's kelp-scented rainstorms; Hwi's quiet reverence turns his brittle fury into honest mourning for a century no ghola can reclaim.",
                        "next": "b4_a06_e18",
                    },
                    {
                        "text": "Memory cuts sharper than a crysknife: halfway through naming Gurney Halleck's baliset chords, Duncan sets his cup down hard, furious at the god who keeps resurrecting his grief.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Hwi notices with gentle wonder that Duncan's descriptions of Caladan echo your own terrace memories word for word—two exiles from the same lost shore trapped in opposing bodies.",
                        "next": "b4_a06_e20",
                    },
                ],
            },
            {
                "text": "Recall in bitter inward silence how many serial Duncans have spoken these exact words before turning their blades.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Detachment wraps around your awareness like dry sand; you measure the familiar cycle of ghola nostalgia and rebellion with the weary patience of a breeder tending stubborn stock.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Treating Duncan's sorrow as a worn script feels suddenly obscene beside Hwi's luminous attention; a cold shame rises inside your council as Paul whispers his old friend's name.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "What you dismiss as repetition proves subtly altered tonight: unlike earlier gholas broken by isolation, this Duncan has found a witness whose pity refuses to treat him as property.",
                        "next": "b4_a06_e18",
                    },
                ],
            },
            {
                "text": "Send a discreet chime through the house comm asking Hwi to review the morning's Ixian tribute scrolls.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The faint silver bell pierces the cedar room with courtly precision; Hwi acknowledges the imperial summons gracefully, reminding Duncan that her mission belongs to statecraft first.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "Duncan freezes at the chime's calculated timing and laughs harshly, telling Hwi that not even a cup of tea escapes the Worm's jealous bell-rope.",
                        "next": "b4_a06_e18",
                    },
                    {
                        "text": "Instead of parting them, your petty interruption draws Hwi's hand firmly over Duncan's wrist; she silences the chime panel and chooses to remain seated beside the grieving soldier.",
                        "next": "b4_a06_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Commingle Paul's first memory of Duncan teaching him blade-work with your compassion for tonight's exile.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Remembering young Duncan grinning across Castle Caladan's practice floor melts the Tyrant's venom into deep sorrow; from afar, you silently bless the one warm hour your old comrade steals.",
                        "next": "b4_a06_e18",
                    },
                    {
                        "text": "Paul's fierce brotherly affection collides with the Worm's territorial fury, splitting your inner council into shouting factions until cinnamon dust curls off your fevered flanks.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "Within Paul's memory surfaces an old fencing maxim Duncan taught him—'watch the defender's eyes when he loves what stands behind him'—foreshadowing exactly how Duncan will strike.",
                        "next": "b4_a06_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e11",
        "title": "The Ember Beneath the Fish Speaker Watch",
        "prose": (
            "Moonlight sharpens the carved basalt mullions outside Hwi's chamber window. Along the lower gallery, "
            "a Fish Speaker captain pauses beneath an almond tree, weighing whether to summon Moneo as shadows "
            "move together behind the rice-paper screen. Inside, Duncan's scarred fingers close over Hwi's wrist, "
            "his swordmaster senses humming with hyper-alert readiness while his voice drops to a whisper—choosing "
            "one defiant pulse of mortal warmth beneath the Citadel's watchful silence."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Hold the Fish Speaker patrol silent under strict discipline, forbidding any violence inside the guest wing.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your standing injunction against zealot intrusion holds firm; the captain lowers her signal lamp and resumes her circuit, keeping the Citadel free of needless blood tonight.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Inside the Fish Speaker barracks, rumors of the captain's hesitation spark indignant whispers among younger priestesses who view Duncan's boldness as sacrilege against Siaynoq.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "By curbing your fanatical guards, you quietly teach Moneo that Hwi's safety outweighs Fish Speaker orthodoxy—a fracture Siona's infiltrators are already noting in coded ledgers.",
                        "next": "b4_a06_e21",
                    },
                ],
            },
            {
                "text": "Allow Moneo to post double Fish Speaker sentries beneath the eaves so Duncan remembers who owns the night.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Additional boots take station in crisp rhythm beneath the almond boughs, enclosing the guest wing in iron ceremonial containment while leaving Duncan unharmed.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "Hearing the metallic click of extra spears outside the lattice hardens Duncan's gaze into lethal flint; he draws Hwi behind the stone hearth as though preparing for a siege.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "Moneo executes the order dutifully yet records the deployment in his private cipher, noting with dread that jealousy has finally infiltrated the God Emperor's security doctrine.",
                        "next": "b4_a06_e19",
                    },
                ],
            },
            {
                "text": "Reflect on how Fish Speaker devotion twists human eros into worship, while Duncan clings to stubborn flesh.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Seeing Duncan reject both barracks lust and fanatical liturgy clarifies why you kept his ancient genetics intact—to anchor humanity's future in ordinary, unbowed desire.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "That philosophical clarity tastes bitterly of ash on your tongue, because the very vitality you preserved in Duncan now blooms inside the chamber you can never enter.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Outside the garden wall, a lone Fish Speaker named Nayla watches the lit window with fierce, troubling confusion—torn between hatred for Duncan and absolute obedience to your word.",
                        "next": "b4_a06_e20",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read the prana-bindu tremor in Duncan's stance from afar and recognize the calm before total commitment.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Through subtle reports of his breath-rate and stride, your Weirding mastery discerns that Duncan has shed his hesitation; he will live fully tonight and face any blade tomorrow.",
                        "next": "b4_a06_e19",
                    },
                    {
                        "text": "Recognizing that warrior's stillness awakens the ancient sandworm's territorial reflex, coiling four tons of muscle so sharply that dust cascades from the crypt ceiling above your head.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "Your somatic reading reveals an eerie symmetry: Duncan's combat poise now mirrors Siona's desert crouch, proving the two rebels are already training their instincts toward a shared strike.",
                        "next": "b4_a06_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e12",
        "title": "Stolen Warmth Beyond the Prescient Cage",
        "prose": (
            "Behind bolted cedar shutters, the oil lamps burn down to a single amber wick. Hwi Noree and Duncan "
            "Idaho hold one another in hushed darkness—two beings crafted inside hidden tanks and no-globes, "
            "reclaiming a single tender night that belongs to neither Ix nor the God Emperor. She traces the old "
            "sword-scar beside his ribs while he breathes the scent of desert lavender from her hair. Three floors "
            "below in your stone vault, your sandtrout hide tightens like dry bronze."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Accept the stolen night as proof that humanity remains unkillably tender despite three millennia of tyranny.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pain becomes austere triumph inside your dark crypt: if two engineered instruments can still choose gentleness in secret, then the human soul has survived your long iron winter.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "High philosophy cannot silence the boy trapped inside your colossal flanks; your vestigial fingers curl helplessly against the dry stone floor as the midnight bell tolls.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "Upstairs in the fading lamplight, Hwi whispers your true name with sudden tears even as Duncan holds her—binding both men together inside an impossible, tragic triangle.",
                        "next": "b4_a06_e22",
                    },
                ],
            },
            {
                "text": "Vow in bitter solitude that no Ixian trap and no rebellious ghola will unseat your mastery over Rakis.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cold imperial purpose floods back through your veins, quenching mortal envy beneath the grand necessity of the Scattering and the stern discipline of the Golden Path.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "Your vow shakes the subterranean archways with a low pre-worm roar that rattles wine-goblets in the guest wing, reminding Hwi how fragile mortal happiness stays beneath your shadow.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "Swearing vengeance upon a night of compassion exposes the very flaw Ixian designers wagered on: a wounded god grows predictable just when Siona's unseen future demands agility.",
                        "next": "b4_a06_e20",
                    },
                ],
            },
            {
                "text": "Step deliberately away from prescience and sleep the dry spice-trance, refusing to watch what is not yours.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You fold your inner gaze inward into scentless desert silence, granting Hwi and Duncan the rare sanctuary of an unwatched hour beneath the silent stars of Rakis.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "Unfiltered dreams punish your forbearance: in the spice-dark you walk again with human legs beside Chani and Hwi alike, waking with dry sobs burning in your throat.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "While you withdraw into trance, an unlogged courier slips past the outer Sareer checkpoint carrying Bene Gesserit ration pleas—and coded notes addressed to Siona's hill cells.",
                        "next": "b4_a06_e21",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Walk through ancestral wedding nights in Sietch Tabr to remember human love without claiming possession.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A thousand calm lovers from Caladan and Arrakis steady your spirit until envy dissolves into luminous witness; you release Hwi from ownership while loving her more deeply than before.",
                        "next": "b4_a06_e20",
                    },
                    {
                        "text": "The intimate flood of remembered skin and breath overwhelms your dry sandtrout nerves, leaving you trembling in the vault as your body mourns what no spice-dream replaces.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "Amid those sunlit memories stands Lady Jessica's stern lesson: lovers who share a secret defiance against a tyrant inevitably become comrades when the tyrant's procession leaves the gates.",
                        "next": "b4_a06_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e13",
        "title": "The Worm's Jealousy in the Deep Crypt",
        "prose": (
            '"The beast beneath my ribs does not read philosophy; it knows only territory, dry sand, and the scent of '
            'rivals." —The Stolen Journals, Entry 4,119. Alone in the windowless basalt crypt beneath the Citadel, '
            "the cinnamon musk rising from your pores thickens to choking intensity. Distant footsteps vibrate down "
            "the stone columns as Moneo hurries into the alcove, his face pale in the glow of a single glowglobe. "
            "Your tail slams against a granite pier, shearing mortar dust across his boots as ancient sandworm fury "
            "demands the ghola's blood."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Seize your racing breath through Harum's inner discipline and order Moneo to keep Duncan unharmed.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your convulsing flanks gradually subside as human sovereignty reclaims the beast; Moneo lowers his trembling hands and whispers quiet thanks that the Tyrant conquered the Worm tonight.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "Forcing the Worm downward leaves a metallic taste of crushed spice across your tongue; Moneo watches the cracked granite pier and wonders how few heartbeats separate peace from carnage.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "Sparing Duncan in the heat of jealousy convinces Moneo of an alarming truth—that you need this particular ghola alive to finish an ending already etched in your journals.",
                        "next": "b4_a06_e23",
                    },
                ],
            },
            {
                "text": "Roar through the vaulted arches that Moneo must remind the ghola how easily four tons crush bone.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The thunderous bellow rings off every stone vault until Moneo drops instinctively to one knee, swearing to confine Duncan under armed watch before first light breaks.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "Even kneeling in terror, Moneo lifts his gray eyes and whispers that slaying another Duncan will break Hwi's heart forever—a truth sharper than any crysknife in the dark.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "Echoes of your fury travel up the ventilation shafts into the Fish Speaker dormitories, convincing zealous guards that the God Emperor himself craves the ghola's execution.",
                        "next": "b4_a06_e21",
                    },
                ],
            },
            {
                "text": "Send Moneo away and endure the Worm's storm in solitary dark, refusing any witness to your humiliation.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo withdraws respectfully behind the heavy bronze crypt doors, leaving you to wrestle the sandworm chemistry into arid calm without scarring your loyal steward.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "Alone with only dust and memory, you thrash against the cold flagstones until sunrise, bruising your own vestigial arms against the prison you cannot shed.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "Shutting Moneo outside denies him clear orders during the most fragile dawn of your reign, leaving him to improvise between Duncan's defiance and Hwi's quiet grace.",
                        "next": "b4_a06_e22",
                    },
                ],
            },
            {
                "text": "[VOICE] Turn the Bene Gesserit Voice inward against your own vocal cords, commanding the waking Worm to sleep.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "A low, resonant command reverberates through your own sternum, compelling the pre-worm ganglia into instant torpor; Moneo stares in hushed reverence at mastery that chains even a living god.",
                        "next": "b4_a06_e21",
                    },
                    {
                        "text": "Wielding Voice against your own hybrid flesh splits your throat with dry fire, leaving you hoarse and dizzy while Moneo scrambles to fetch an unwatered cinnamon compress.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "Silencing the Worm with a single pitched syllable proves to Moneo that your emotional outbursts are never fully blind—making him wonder whether even tonight's jealousy was partly staged.",
                        "next": "b4_a06_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e14",
        "title": "Dawn Ashes on the Citadel Parapet",
        "prose": (
            "First crimson light bleeds across the walled Sareer as Duncan Idaho emerges onto the wind-scoured "
            "battlement, tunic collar unfastened and dark hair tousled by the dry desert draft. The exhaustion "
            "of a sleepless night sits lightly upon him compared to the steady blaze in his eyes. Waiting beside "
            "the stone merlon stands Moneo with a folded dispatch cylinder and an unreadable Atreides frown, "
            "studying the swordmaster as a veterinarian studies a thoroughbred poised to bolt."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Have Moneo deliver your quiet pardon before breakfast, denying Duncan the martyrdom of a royal purge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo offers the brief, dignified message without mockery; Duncan blinks in wary disbelief, disarmed for the moment by magnanimity he never expected from a four-ton tyrant.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "Your swift pardon tastes like refined condescension to Duncan's proud ears; he snaps that an emperor who forgives a stolen night treats both lovers as disposable toys.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "While Duncan scowls over the parchment, Moneo quietly slips a second wax-sealed warning into his palm—proving the majordomo fears Siona's temper more than your wrath.",
                        "next": "b4_a06_e24",
                    },
                ],
            },
            {
                "text": "Instruct Moneo to strip Duncan's ceremonial command for one week, marking the breach in Citadel ledgers.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo cites Fish Speaker protocol cleanly and collects Duncan's silver gorget, restoring visible court hierarchy before gossip can erode discipline across the barracks.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "Duncan tears the gorget loose and drops it clattering onto the parapet stone, swearing loudly that no badge forged by a worm ever bound a true Atreides swordmaster.",
                        "next": "b4_a06_e24",
                    },
                    {
                        "text": "Stripping his uniform frees Duncan from daily guard rosters—giving him seven unguarded afternoons to inspect the high gorge roads beside Siona's quiet scouts.",
                        "next": "b4_a06_e22",
                    },
                ],
            },
            {
                "text": "Leave Moneo to speak man to man about the burden of serving an incomprehensible Atreides vision.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaning side by side on the cool stone, Moneo speaks bluntly of the terror required to keep humankind alive; Duncan listens in reluctant respect to the older man's scars.",
                        "next": "b4_a06_e24",
                    },
                    {
                        "text": "Duncan rejects Moneo's weary fatalism with hot scorn, asking how an Atreides heir can bow beside a monster while claiming to serve humanity's liberty.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "In the hush after Moneo's speech, Duncan realizes with chilling clarity that Moneo expects to die alongside you—and already knows his own daughter stands on the other side.",
                        "next": "b4_a06_e23",
                    },
                ],
            },
            {
                "text": "[MENTAT] Read Duncan's dawn posture from Moneo's report and map the exact fracture between love and regicide.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Synthesizing Moneo's micro-observations, your Mentat array maps the clean shift in Duncan's resolve: Hwi's warmth did not sedate him—it anchored his courage to strike cleanly when the road narrows.",
                        "next": "b4_a06_e22",
                    },
                    {
                        "text": "Your analytical detachment grates brutally against the lingering ache of dawn; reducing Hwi's gentle mercy and Duncan's passion to tactical vectors feels dangerously close to Ixian sterility.",
                        "next": "b4_a06_e24",
                    },
                    {
                        "text": "A stray data point glints inside Moneo's marginalia: Duncan asked specifically about the Bene Gesserit envoy waiting at the outer ramp, sensing an alliance where none existed yesterday.",
                        "next": "b4_a06_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e15",
        "title": "Hwi's Confession Before the Royal Cart",
        "prose": (
            "Morning air smells of scorched thyme beneath the dry cypresses where Hwi Noree waits alone beside "
            "your Royal Cart. She wears simple undyed linen with no Ixian jewels, her dark eyes rimmed with "
            "sleepless honesty. Before you can utter a syllable, she bows her head and confesses the night she "
            "shared with Duncan Idaho—hiding nothing, begging no excuse, whispering only that she could not "
            "bear to leave a lost human soul shivering in the cold of another age."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Forgive her without theatrical reproach, acknowledging that you cannot give her the human body she deserves.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi drops softly to her knees beside the suspensor chassis, pressing her forehead briefly to the dry rail in overflowing gratitude; her candor binds her to your soul deeper than marriage vows.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "Yet your gentle absolution cuts her twice as sharply; she whispers through tears that your noble sacrifice makes her guilt heavier than any tyrant's rage could ever weigh.",
                        "next": "b4_a06_e24",
                    },
                    {
                        "text": "Forgiving her publicly before the distant garden sentries shatters every Fish Speaker assumption about imperial jealousy, stirring quiet awe—and dangerous resentment—among the zealous ranks.",
                        "next": "b4_a06_e17",
                    },
                ],
            },
            {
                "text": "Tell her plainly how the betrayal burned through your blood, refusing to hide your wound behind godlike poise.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi receives the full weight of your honest sorrow without turning away, reaching up to dry her own cheeks as she accepts you finally as a wounded man rather than a statue.",
                        "next": "b4_a06_e24",
                    },
                    {
                        "text": "The raw ache in your confession wakes an answering tremor in your pre-worm hide; the cart lurches half a hand's breadth, startling Hwi back against the dry cypress trunk.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "Baring your pain so cleanly teaches Hwi a terrifying lesson: she holds more power over the God Emperor's peace than Wallach IX, Ix, and the Spacing Guild combined.",
                        "next": "b4_a06_e23",
                    },
                ],
            },
            {
                "text": "Ask quietly whether she still chooses to ride beside you toward the wedding at ancient Tuono.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without a flicker of doubt, Hwi lays her hand over her heart and swears she will ride beside your cart through dust or rain until the very end of your road.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "Her immediate assent sounds heartbreakingly brave, yet you catch the micro-hesitation around her mouth—she knows the road to Tuono crosses a gorge where loyalties must collide.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "Invoking the Tuono wedding seals her fate beside yours even as she still carries Duncan's scent upon her linen sleeve—a doomed symmetry worthy of old Atreides tragedy.",
                        "next": "b4_a06_e24",
                    },
                ],
            },
            {
                "text": "[VOICE] Wrap your reply in a hushed, healing register that lifts the crushing Ixian guilt from her chest.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Using Voice for mercy rather than compulsion, you untangle the choking tension in Hwi's throat until her shoulders unclench and calm clarity returns to her clear brown eyes.",
                        "next": "b4_a06_e23",
                    },
                    {
                        "text": "Hwi senses the subtle harmonic smoothing her breathing and stiffens gently, asking you never to soothe her pain with Bene Gesserit artistry when simple truth suffices.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "Even the gentlest vocal resonance reveals an unexpected counter-note in her nervous system: Hwi fears far more for what Duncan is plotting with Siona than for your anger.",
                        "next": "b4_a06_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e16",
        "title": "The Price of a Ghola's Heart",
        "prose": (
            "Midmorning glare bleaches the limestone court where Duncan Idaho stands alone before your Royal Cart. "
            "He refuses to kneel, his boots planted at shoulder width and his left thumb hooked near the hilt of "
            "a ceremonial crysknife. Behind the high iron grille, two Fish Speaker sentries wait with knuckles white "
            "on their staffs. Duncan meets your spice-blue stare squarely, daring you to crush yet another ghola "
            "for daring to love a living woman instead of worshipping a fossil."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Smile thinly and tell Duncan that a man who cannot claim warmth makes a worthless sire for humanity.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your blunt, unsentimental logic catches Duncan off balance; his hand drops slowly from his hilt as he realizes you value his fierce human appetite over obedient courtiers.",
                        "next": "b4_a06_e24",
                    },
                    {
                        "text": "Calling him a sire ignites pure Caladan fury across Duncan's tanned face; he spits onto the limestone flagstones and vows he will never serve as your prized stud.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "Unseen behind an upper colonnade, Siona hears your sardonic breeding remark—and her simmering hatred for your genetic tyranny crystallizes into cold, patient certainty.",
                        "next": "b4_a06_e18",
                    },
                ],
            },
            {
                "text": "Remind Duncan softly of Duke Leto's honor, asking whether stealing another man's betrothed fits Caladan's code.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking his original Duke hits the exact seam of Duncan's conscience; his eyes drop for a heartbeat, acknowledging an older oath of honor that neither hate nor grief erases.",
                        "next": "b4_a06_e17",
                    },
                    {
                        "text": "Duncan shoots back fiercely that Duke Leto never imprisoned a woman beside a four-ton monster, flinging your grandfather's nobility straight back into your impassive face.",
                        "next": "b4_a06_e18",
                    },
                    {
                        "text": "Invoking dead Caladan reminds Duncan of the cruel irony binding him to Siona: the old Atreides house died long ago, leaving only rebels to carry its conscience forward.",
                        "next": "b4_a06_e24",
                    },
                ],
            },
            {
                "text": "Dismiss the sentries and challenge Duncan to stay alive long enough to see why you built this cage.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The sentries march out in crisp silence, leaving the two ancient adversaries alone in blazing sunlight; Duncan studies your colossal patience and accepts the unspoken truce until reckoning comes.",
                        "next": "b4_a06_e18",
                    },
                    {
                        "text": "Duncan answers with a flat, mirthless laugh, warning you that he has seen enough of your cage already and intends to pry its rusted bars open with bare hands.",
                        "next": "b4_a06_e24",
                    },
                    {
                        "text": "Turning away from the sunlit court, Duncan immediately seeks out Siona near the stables—not to plot blind murder, but to demand what comes after the Tyrant falls.",
                        "next": "b4_a06_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e17",
        "title": "Supplicants at the Dust-Choked Gate",
        "prose": (
            '"Without melange, the Agony becomes mere slaughter and our memories scatter like chaff in the void." '
            "—Wallach IX Secret Dispatch, 13,724 AG. Noon glare hammers the Citadel's outer basalt ramp where "
            "Reverend Mother Anteac and two black-robed acolytes wait outside the Fish Speaker checkpoints. "
            "Their lips are parched and stained only pale blue from watered spice rations. Between them rests "
            "an empty brass-bound melange coffer carried like a beggar's bowl, while Moneo awaits your word at the gate."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_jessica",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Admit Reverend Mother Anteac immediately with cool courtesy, refusing petty humiliation at the sun-baked gate.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo signals the bronze portcullis raised at once; Anteac enters the cool colonnade with rigid dignity intact, silently noting that the Tyrant still honors ancient protocol.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Fish Speaker sentries murmur beneath their breath at your swift leniency, resenting how easily the proud witches of Wallach IX bypass the dusty wait forced on planetary governors.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Anteac's acolytes exchange a fraction-of-a-second glance beneath their hoods, interpreting prompt admission as proof that you require a Sisterhood favor before your procession departs.",
                        "next": "b4_a11_e03",
                    },
                ],
            },
            {
                "text": "Leave the Bene Gesserit delegation standing one full hour in the Sareer heat so scarcity etches into their bones.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sixty scorching minutes strip away the last polish of Wallach IX arrogance; when Moneo finally opens the arch, Anteac enters humbled by the true geometry of the spice chokehold.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Anteac endures the furnace sun through immaculate prana-bindu control without sweating a single drop, turning your calculated delay into an austere display of Sisterhood endurance.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "From an upper terrace window, Hwi watches the old Reverend Mother trembling faintly beneath her black cowl—and a quiet shadow of grief dims her trust in your mercy.",
                        "next": "b4_a11_e01",
                    },
                ],
            },
            {
                "text": "Inspect the empty brass coffer through Moneo's scouts first, checking for Tleilaxu or Ixian micro-sensors.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo's sweeps reveal no listening crystals or poison vials—only scrubbed brass worn thin by decades of dwindling melange shipments, verifying Wallach IX's genuine desperation.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Forcing a Truthsayer's baggage to be pried open on the dusty ramp draws a sharp glint of fury from Anteac's eyes, hardening the Sisterhood's covert resentment against your rule.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "While Fish Speakers tap the brass chest for hidden compartments, one quiet acolyte memorizes the exact wheel-spacing and armor rivets of your waiting Royal Cart.",
                        "next": "b4_a11_e02",
                    },
                ],
            },
            {
                "text": "[MENTAT] Estimate Wallach IX's remaining spice reserves from the faded blue tint of Anteac's sclera.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "From the pale dilution in her eyes and the dry tremor along her knuckles, your Mentat calculus pins Wallach IX at fourteen months from fatal withdrawal—giving you total diplomatic leverage.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Anteac reads your rapid diagnostic glance instantly and straightens her bent spine, realizing with icy dread that the Tyrant measures her Sisterhood's life expectancy to the gram.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Yet the faded blue tint reveals an anomalous counter-fact: Wallach IX is rationing spice far harder than necessary, meaning they are secretly hoarding melange for an off-world contingency.",
                        "next": "b4_a11_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e18",
        "title": "The Empty Coffer of Wallach IX",
        "prose": (
            "Inside the cool, high-vaulted Audience Hall, Reverend Mother Anteac sets the empty brass coffer upon "
            "the black basalt floor before your Royal Cart. Ten thousand years of Bene Gesserit majesty weigh on "
            "her thin shoulders as she folds her gnarled hands and lowers her pride to the stone. In an austere "
            "whisper echoing beneath the rafters, she begs the God Emperor for twenty kilograms of raw melange so "
            "her elder Sisters need not die screaming in withdrawal while Hwi watches silently beside the dais."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Grant half the requested melange on strict condition that Wallach IX surrenders its secret breeding records.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Anteac closes her pale-blue eyes in bitter defeat and bows over the brass coffer, trading centuries of closely guarded genealogies to keep her aging Sisters breathing.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Anteac lifts her chin and refuses to betray the Sisterhood's genetic index even under threat of death, leaving the brass lid open between you like an unhealed wound.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "She agrees to hand over the scrolls—yet you know from ten thousand years of Bene Gesserit statecraft that the real breeding register already left Wallach IX aboard a Guild courier.",
                        "next": "b4_a11_e04",
                    },
                ],
            },
            {
                "text": "Refuse her outright and lecture the Order on how its blind arrogance birthed the need for your tyranny.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stern indictment echoes down the black hall until Anteac's acolytes tremble; you remind the Sisterhood that they bred the Kwisatz Haderach without daring to shoulder his burden.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Hwi takes one involuntary step forward beside your cart, her face stricken by the merciless spectacle of starving old women turned away empty-handed from vaults bursting with spice.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Leaving Anteac empty-handed guarantees that Wallach IX will throw its hidden coin and covert couriers behind whichever rebel blade finally breaks your monopoly along the river road.",
                        "next": "b4_a11_e02",
                    },
                ],
            },
            {
                "text": "Measure out the full twenty kilograms without public humiliation, teaching the Sisterhood a lesson in grace.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rich cinnamon scent blooms across the hall as stewards fill the brass chest; Anteac bows in stunned silence while Hwi smiles through bright tears at your unexpected mercy.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Moneo stiffens beside the ledger stand, whispering afterward that generous spice gifts signal impending transition—fueling dangerous rumors across CHOAM and the Guild that your reign nears sunset.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Anteac accepts the brimming coffer with flawless humility, yet her Truthsayer gaze lingers intently on Hwi—correctly deducing who softened the God Emperor's iron fist today.",
                        "next": "b4_a11_e03",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike the exact archaic Bene Gesserit cadence of Mother Superior Raquella to command Anteac's raw truth.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Hearing their ancient founder's exact pitch vibrate from four tons of sandtrout drops Anteac breathless onto the stone; she confesses honestly that the Order seeks survival, not a new throne.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Anteac resists the ancestral resonance with terrifying prana-bindu rigor, blood trickling from her bitten lip as she proves the Sisterhood's spine has not snapped under three millennia of rule.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Compelled by Raquella's cadence, Anteac blurts one unguarded fragment before locking her tongue—revealing that Wallach IX already suspects Siona carries an invisible shield in her Atreides blood.",
                        "next": "b4_a11_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e19",
        "title": "Jessica's Ghost Among the Black Robes",
        "prose": (
            "As Reverend Mother Anteac regulates her pulse with microscopic precision beneath the vaulted ceiling, "
            "Lady Jessica's unmistakable voice breaks free inside your Other Memory. Fierce, aristocratic, and "
            "unrepentantly maternal, your grandmother dissects Anteac's hidden postures—mocking Wallach IX's "
            "panic while warning you not to starve into extinction the only living archive of human breeding wisdom. "
            "Outside, Moneo watches your eyes glaze with ancestral dialogue and holds the hall utterly silent."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Heed Jessica's counsel and preserve a survival ration for Wallach IX so humanity keeps its living memory-bank.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica's sharp approval settles inside your council like cool water; you authorize a recurring survival stipend that keeps the Sisterhood alive yet lean enough to learn humility.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Older Fremen voices inside your bloodline roar against sparing the witches who once schemed against Paul and Chani, forcing a visible shudder through your armored shoulders.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Anteac notices the sudden, uncanny shift in your posture and whispers Lady Jessica's ancient heresy-name under her breath, realizing the traitor-mother still guides the Tyrant from within.",
                        "next": "b4_a11_e05",
                    },
                ],
            },
            {
                "text": "Rebuke Jessica's ghost internally, insisting that your Fish Speakers have replaced the Sisterhood's obsolete craft.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You assert sovereign command over your inner memories, silencing Jessica's debate while reminding Anteac coldly that Fish Speaker pragmatism outgrew Wallach IX's secret parlors centuries ago.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Jessica laughs wryly inside your mind, asking how long fanatical priestesses will endure after your death before they shatter into warring sects without Bene Gesserit discipline.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Dismissing the Sisterhood as obsolete stiffens Anteac's quiet resolve; she leaves the dais determined to outlive both your Fish Speakers and your four-ton body.",
                        "next": "b4_a11_e03",
                    },
                ],
            },
            {
                "text": "Speak one cryptic phrase only Jessica's lineage remembers, testing whether Wallach IX still preserves her lessons.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Anteac freezes mid-bow as the forgotten Caladan maxim rings across the hall; tears glint briefly in her austere eyes as she acknowledges the unbroken thread between renegade and Mother.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Your cryptic taunt rattles Moneo more than Anteac, reminding the weary majordomo that he serves an immortal parliament of ghosts whose private jokes span millennia.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Anteac answers with the exact countersign from Jessica's final exile on Caladan—proving the Sisterhood quietly rehabilitated your grandmother's defiance in secret training halls.",
                        "next": "b4_a11_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invite Lady Jessica's poise to the foreground of your council without yielding ego sovereignty.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "With immaculate inner balance, you channel Jessica's serene Truthsayer grace across your gaze; Anteac drops her guarded armor completely and speaks as Sister to living archive.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Alia's tragic shadow flickers behind Jessica's silhouette, reminding you how swiftly open ancestral doors invite Abomination; you seal the inner council with sweat chilling your brow.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Recognizing Jessica's unmistakable calm behind your blue eyes, Anteac realizes you will soon leave the Citadel—and quietly asks whether the Sisterhood will be left intact for the Scattering.",
                        "next": "b4_a11_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e20",
        "title": "The Whispered Pitch of a Beggar's Voice",
        "prose": (
            "Desperation sharpens Reverend Mother Anteac into a blade. Knowing her Bene Gesserit Voice breaks "
            "harmlessly against your three-millennia immunity, she shifts her angle three degrees toward Hwi Noree "
            "standing beside your cart. Beneath an ostensibly humble plea for dying Sisters on Wallach IX, Anteac "
            "weaves a hairline sub-harmonic aimed squarely at Hwi's compassionate breast—coaxing the Ixian envoy "
            "to intercede on the Sisterhood's behalf before the silent court."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Shatter Anteac's sub-harmonic instantly with a dry thunderclap of Imperial rebuke across the marble floor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp vocal snap breaks the manipulative pitch mid-syllable; Anteac staggers half a pace backward while Hwi blinks awake, spared the subtle compulsion aimed at her heart.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "The sheer violence of your protective snap rattles the crystal chandeliers overhead, leaving Hwi trembling—not at Anteac's trickery, but at the sudden terror blazing in your voice.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Exposing Anteac's gambit so fiercely reveals your deepest vulnerability to every watching Bene Gesserit acolyte: touch Hwi Noree, and the calm God Emperor reacts like a cornered beast.",
                        "next": "b4_a11_e06",
                    },
                ],
            },
            {
                "text": "Watch in silent stillness to see whether Hwi's unforced innocence resists the Sisterhood's ancient tool.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi listens to the veiled pitch, smiles sorrowfully, and tells Anteac she would gladly plead for starving Sisters without being pushed—leaving the Reverend Mother blushing in rare shame.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "The sub-harmonic tugs visibly at Hwi's gentle empathy until her eyes brim and she steps forward unsteadily, proving Ixian kindness still lacks armor against seasoned Truthsayers.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Permitting the experiment coldly while Hwi stands unprotected draws a sharp, reproachful glare from Moneo—who wonders whether even the woman you love remains merely another laboratory test.",
                        "next": "b4_a11_e04",
                    },
                ],
            },
            {
                "text": "Interrupt smoothly with dry irony, asking Anteac when Wallach IX began begging Ixian angels for charity.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your surgical mockery cuts the tension without violence; Anteac withdraws the hidden pitch immediately and lowers her gaze, conceding defeat on the Sisterhood's oldest battlefield.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Anteac counters smoothly that survival makes pragmatists of every order, turning your sarcasm back upon an Emperor who hoards melange while preaching human endurance.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Calling Hwi an Ixian angel stings Hwi far more than Anteac, reminding the gentle envoy that court politics still treats her as a fabricated artifact rather than a woman.",
                        "next": "b4_a11_e05",
                    },
                ],
            },
            {
                "text": "[VOICE] Phase-invert Anteac's hidden frequency silently so her own compulsion reflects gently back upon her conscience.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.13,
                "reactions": [
                    {
                        "text": "Your counter-harmonic cancels Anteac's pitch mid-air without alarming Hwi; the Reverend Mother's breath catches in awe as she recognizes a Voice discipline three thousand years beyond Wallach IX.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "The acoustic collision rings sharply against Anteac's inner ear, dropping one young acolyte to her knees in sudden vertigo and chilling the diplomatic air across the dais.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Deflected cleanly back upon herself, Anteac suddenly speaks her unvarnished fear aloud: if you die without restoring wild sandworms, the Bene Gesserit will vanish inside two generations.",
                        "next": "b4_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e21",
        "title": "Moneo's Ledger of the Hoarded Vaults",
        "prose": (
            "After the Bene Gesserit delegation is escorted to the waiting antechamber, Moneo steps beside your "
            "Royal Cart and unrolls a glowing ridulian-crystal manifest. Column after column lists the sealed "
            "melange silos buried deep beneath the Sareer—mountains of raw cinnamon wealth sufficient to purchase "
            "every remaining House Major twice over. Quietly, Moneo raises his tired gray eyes and asks whether "
            "starving Wallach IX truly serves the Golden Path, or merely feeds an ancient Atreides grudge."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Explain to Moneo that scarcity forces every order—Guild, Ix, and Sisterhood—to outgrow spice addiction.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Understanding dawns slowly behind Moneo's lined brow; he rolls the crystal ledger shut with renewed steadiness, grasping how your cruel spice famine births mechanical navigation and freedom.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Moneo accepts the grand design dutifully yet murmurs that dying Reverend Mothers pay for tomorrow's freedom in very real agony today—a cost no neat ledger erases.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "While Moneo seals the manifest, he glances briefly toward the vault coordinates of Sietch Tabr, realizing you have hidden a secret reserve meant to be found long after your fall.",
                        "next": "b4_a11_e07",
                    },
                ],
            },
            {
                "text": "Authorize a quiet emergency spice stipend for Wallach IX, recorded under Moneo's personal seal.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief softens Moneo's austere posture as he enters the discreet allocation; keeping the Sisterhood intact preserves a vital counterweight when the Fish Speaker empire eventually fragments.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Issuing a secret stipend forces Moneo to conceal the transfer from senior Fish Speaker auditors, adding one more brittle lie onto his already burdened shoulders.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Yet Wallach IX's analysts will trace Moneo's private seal instantly—reading mercy not as strength, but as an old majordomo quietly buying allies for a post-Tyrant galaxy.",
                        "next": "b4_a11_e05",
                    },
                ],
            },
            {
                "text": "Keep the vaults sealed tight and order Moneo to double the melange price charged to Spacing Guild envoys.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo inscribes the harsh decree with crisp precision, tightening the imperial tourniquet so every faction feels the urgent heat driving them toward Ixian no-ships.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Your majordomo hesitates a fraction too long before stamping the wax, warning quietly that squeezing Guild and Sisterhood simultaneously invites a desperate joint assassination attempt.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Doubling the tariff accelerates exactly the secret traffic you foresaw: smugglers aligned with Siona's mountain rebels receive fresh off-world lasguns before sunset.",
                        "next": "b4_a11_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e22",
        "title": "Hwi's Mercy for the Starving Order",
        "prose": (
            "Quiet shadows lengthen across the Audience Hall once Moneo departs. Hwi Noree steps softly to the "
            "vacant basalt plinth where Anteac knelt, brushing a stray speck of cinnamon dust from the floor with "
            "her fingertips. Turning tear-bright eyes back toward your vast silhouette, she asks in a hushed, "
            "unafraid whisper whether a god who starves old mothers to teach humanity courage can still recognize "
            "uncalculated mercy when it stands beside his throne."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ecology_Spice",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Place the final spice-ration seal in Hwi's own hands, letting her conscience temper your three-millennia iron.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi cradles the heavy gold signet against her breast with quiet awe, dispatching a measured mercy ration that preserves both Anteac's elders and your own fragile humanity.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Granting Hwi sovereign authority over melange sends immediate shockwaves through Fish Speaker command, convincing fanatical captains that the Ixian bride has bewitched their God.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Holding your signet, Hwi realizes with quiet heartbreak that you are teaching her how to grieve responsibly for an empire she will not live long enough to rule.",
                        "next": "b4_a11_e08",
                    },
                ],
            },
            {
                "text": "Hold fast to the terrible necessity of the Golden Path, reminding her that pity once doomed whole worlds.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You speak gently yet immovably of Kralizec and the hunter-seekers waiting in the dark; Hwi bows her head, weeping not against your wisdom but for the cruelty of the universe itself.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Hwi answers softly that a universe saved without tenderness hardly differs from extinction, leaving a quiet, aching rift floating between her linen sleeve and your armored rail.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Defending iron necessity to the one soul who genuinely loves you feels strangely like rehearsing your own defense before a silent court of future historians.",
                        "next": "b4_a11_e06",
                    },
                ],
            },
            {
                "text": "Tell her honestly that her question is the exact human music you starved yourself three thousand years to keep alive.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi's tears brighten into a radiant, sorrowful smile as she lays her palm once more beside your cowl—understanding at last why the Tyrant needed her voice before the end.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Your tender admission opens the floodgate of unspoken grief; Hwi begs softly to turn back from the Tuono road and keep one quiet season inside the sunlit garden.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Even in that luminous hush, both of you hear the muffled clank of armored escort wagons rolling into the courtyard—the inevitable machinery of the bridge already turning.",
                        "next": "b4_a11_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Share the buried memory of Paul weeping over sixty-one billion dead so Hwi sees what your tyranny prevents.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Through Paul's searing memory of burning worlds and silent oceans, Hwi grasps the scale of the horror you hold at bay; she clasps her hands in solemn solidarity beside your cart.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Reliving Muad'Dib's Jihad-guilt drains the color from your exposed cheeks until Hwi rushes forward to steady your trembling hand, horrified by the ocean of ghosts you carry alone.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Seeing Paul's failure beside your ruthless peace clarifies a devastating truth in Hwi's eyes: every Atreides oracle ends by paying for humanity's future with the lives of those they love.",
                        "next": "b4_a11_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e23",
        "title": "Duncan Watching the Spice Chokehold",
        "prose": (
            "From the shadowed stone gallery overlooking the Audience Hall, Duncan Idaho witnessed Reverend Mother "
            "Anteac's humbled departure and the quiet tears gleaming upon Hwi Noree's cheeks. Now he intercepts "
            "your escort in the vaulted archway, jaw set like iron and fists clenched at his sides. In ringing "
            "defiance audible to every guard, he swears that any god who chains humanity through chemical starvation "
            "earns whatever rebel knife waits along the Royal Road."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Meet Duncan's fury with calm iron, telling him that hatred of tyrants is the exact lesson he was reborn to teach.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your serene acceptance of his rage unnerves Duncan far more than whips or chains; he stares into your fathomless blue eyes and realizes he is walking straight into your lesson.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Duncan snarls that he refuses to play puppet inside your grand classroom, brushing past your Fish Speaker guards with fierce strides toward the outer stables and Siona's hills.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "In the shadow of the archway, Nayla memorizes every treasonous word Duncan shouts—not to arrest him, but to weigh how her sacred obedience to Siona aligns with your secret will.",
                        "next": "b4_a11_e01",
                    },
                ],
            },
            {
                "text": "Warn Duncan sharply that treason spoken beside armed Fish Speakers risks spilling Hwi's blood alongside his own.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mentioning Hwi's peril freezes Duncan mid-stride; the old swordmaster lowers his voice and steps back from the spears, unwilling to draw steel where an innocent envoy might fall.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Duncan accuses you fiercely of using Hwi Noree as a living shield for your armored cart, his contempt ringing down the gallery until even your guards avert their eyes.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Warning him about Hwi's danger plants an agonizing hesitation in Duncan's chest—one that will haunt his hands when the royal convoy later rolls onto the high suspension bridge.",
                        "next": "b4_a11_e07",
                    },
                ],
            },
            {
                "text": "Release Duncan from Citadel quarters entirely, assigning him openly to scout the high road above the Idaho gorge.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan accepts the unexpected posting with narrowed, vigilant eyes, marching out beneath the dry arch toward the exact high cliffs where Siona and fate await him.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Moneo grips his baton tightly at your reckless order, whispering that handing the furious ghola unmonitored command above the river gorge amounts to writing your own epitaph.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "As Duncan saddles a mount in the courtyard, he pauses to glance once up at Hwi's lit balcony—torn between saving the woman he held and freeing ten thousand captive worlds.",
                        "next": "b4_a11_e08",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your tone to old Duke Leto's quiet command pitch and tell Duncan to watch carefully when the bridge sings.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "His original Duke's unmistakable cadence cuts through three millennia of rage; Duncan straightens in involuntary salute, understanding at last that his rebellion completes an Atreides oath.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Hearing a four-ton sandworm mimic Duke Leto's beloved voice twists Duncan's gut in revulsion; he claps his hands over his ears and storms from the archway swearing blood.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "The riddle of the singing bridge locks permanently inside Duncan's Mentat memory—giving him the precise cue to coordinate Siona's ambush when the royal convoy crosses the Idaho River.",
                        "next": "b4_a11_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a06_e24",
        "title": "The Scent of Rain Beyond the Sareer",
        "prose": (
            '"Before the bridge fell, the garden smelled of bruised thyme and coming rain, and the God Emperor smiled '
            'like a boy leaving school." —Oral History of the Fish Speakers. Violet storm-clouds stack above the '
            "distant Idaho River gorge as dusk settles over the Citadel. Reverend Mother Anteac's litter vanishes "
            "down the dust road; Duncan's figure rides toward the rebel ridges; and Moneo signals the royal escort "
            "banners raised. Beside your armored cart, Hwi lays her calm hand upon the brass rail, ready for Tuono."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Command the Royal Road procession forward beneath the darkening sky, embracing Siona's unseen horizon.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Suspensors hum steadily as the great bronze gates swing open; Hwi walks peacefully beside your flank while Moneo squares his shoulders, marching knowingly toward the river gorge.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "A sharp gust of wet valley wind stings your exposed temples at the threshold, triggering a sudden protective hiss from your sandtrout hide as Moneo grips the weather-canopy.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Stepping onto the Royal Road without consulting a single oracle thread grants you the wild, intoxicating surprise you craved—knowing Siona's blind spot waits just beyond the bridge.",
                        "next": "b4_a11_e02",
                    },
                ],
            },
            {
                "text": "Pause one heartbeat at the dry-garden parapet to memorize Hwi's calm profile before the storm reaches Rakis.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You seal the scent of crushed rosemary, warm stone, and Hwi's gentle eyes inside your deepest pearl of awareness—a human treasure no river water can ever wash away.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Moneo clears his throat softly beside the banner-bearers, reminding you that delayed departures unsettle the Fish Speaker columns waiting along the muddy river causeway.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Hwi catches your lingering gaze and smiles with heartbreaking intuition, whispering that whatever waits above the boiling water, neither of you will face it unloved.",
                        "next": "b4_a11_e08",
                    },
                ],
            },
            {
                "text": "Order Moneo to double the escort discipline and ride openly in state so every witness sees the Tyrant unafraid.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blue Fish Speaker standards snap proudly in the rising wind as your cart glides down the basalt ramp, displaying three millennia of unshaken imperial majesty to the watching hills.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "The theatrical pomp leaves Hwi strangely quiet beneath the velvet awning, mourning how even your final afternoon of grace must wear the stiff armor of empire.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Rolling down the causeway in bright ceremonial array gives the unseen figures perched above the Idaho suspension span a flawless sightline as the first raindrops strike stone.",
                        "next": "b4_a11_e01",
                    },
                ],
            },
        ],
    },
]

