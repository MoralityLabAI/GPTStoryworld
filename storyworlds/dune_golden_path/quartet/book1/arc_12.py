"""Book I (Dune) · Arc 12: The Imperial Hall, Guild Standoff, Feyd-Rautha's Kanly, and Precipice of the Jihad.

23 bespoke SweepWeave 0.1.9 encounters (b1_a12_e01 .. b1_a12_e23).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b1_a12_e01",
        "title": "The Conquered Audience Hall",
        "prose": (
            "\"At the end of storm and siege, a throne room smells less of incense than of scorched plasteel, "
            "spilled spice, and unspoken fear.\" —from Manual of Muad'Dib by the Princess Irulan. "
            "You cross the blasted threshold of Emperor Shaddam IV's metallic hutment while desert dust drifts "
            "through ragged hull vents. Dead Sardaukar flank the crimson dais where the Padishah Emperor stands "
            "rigid beside golden-haired Irulan, hooded Reverend Mother Mohiam, and two pallid Guild envoys. "
            "Lady Jessica waits near your shoulder, fingers tracing a discreet Bene Gesserit warning along her cloak."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Advance straight to the imperial carpet in dusty stillsuit boots without offering Corrino courtly bows.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sand-gritted stride strips ten thousand years of imperial theater down to bare desert law, forcing Shaddam's courtiers back while Irulan studies your composure with fascinated dread.",
                        "next": "b1_a12_e09",
                    },
                    {
                        "text": "Emperor Shaddam stiffens and demands by what right a renegade outlaw tramples the Imperial seal, drawing angry murmurs from captured nobles who still mistake ceremony for power.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "Ignoring royal etiquette emboldens your Fedaykin guards to tighten their semicircle, yet Jessica's cool glance reveals that Irulan is already mapping your desert pride for future leverage.",
                        "next": "b1_a12_e11",
                    },
                ],
            },
            {
                "text": "Salute the fallen Sardaukar honorably and address Emperor Shaddam under the formal forms of the Landsraad.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honoring the dead elite corps disarms the room's panic at once, signaling to Irulan and the shaken noble witnesses that an Atreides Duke still remembers the Great Convention.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "Shaddam answers your courtly salute with a wintry sneer, accusing House Atreides of hiding fanatic desert brigands behind polished phrases while his Burseg guards clutch shattered hilts.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "Though your stately poise reassures the captive Landsraad observers, Stilgar's jaw hardens behind you, silently reminding you that desert tribesmen bleed poorly for imperial manners.",
                        "next": "b1_a12_e09",
                    },
                ],
            },
            {
                "text": "Hold your ground by the entrance and read every courtier's weapon weight, breathing cadence, and hidden allegiance.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unhurried silence lets the hall's tension crack on its own, exposing the trembling hands of the Guild representatives and the lethal stillness of the small count beside the throne.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "Reverend Mother Mohiam seizes the pause to hiss sharp insults toward your retainers, forcing you to reclaim command of the floor before courtly whispers erode your authority.",
                        "next": "b1_a12_e09",
                    },
                    {
                        "text": "Lingering at the doorway gives Irulan time to exchange a swift finger-code with Mohiam, proving the royal daughter already weighs how to bind your victory inside Sisterhood parchment.",
                        "next": "b1_a12_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop a low, iron-edged resonance across the vault so every whispering noble freezes on their heels.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your pitch vibrates straight through sternum and steel hull alike, snapping every murmuring tongue quiet as Irulan inhales sharply in recognition of a Voice surpassing even her Mother's.",
                        "next": "b1_a12_e09",
                    },
                    {
                        "text": "Half the courtiers drop to one knee involuntarily, yet Reverend Mother Mohiam braces against the shockwave with blazing eyes, resenting a male heir wielding the Sisterhood's supreme instrument.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "As the hall submits to your vocal command, Jessica's sudden pallor betrays a bitter truth: the boy she trained to survive has become an instrument nobody in the room can leash.",
                        "next": "b1_a12_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e02",
        "title": "The Water of Death Ultimatum",
        "prose": (
            "Two gray-robed Spacing Guild representatives edge forward from behind the Emperor's dais, their "
            "blue-on-blue eyes masked behind thick dark contact lenses. Through the shattered blast-shutters "
            "you feel the orbital weight of dozens of Heighliners poised to drop Great House legions onto Arrakis. "
            "You gesture toward the desert horizon where your Fedaykin wait beside raw Water of Life primed above "
            "a vast pre-spice mass. One catalyst drop will start an irreversible chain reaction, killing every "
            "sandworm and ending melange forever across the Known Universe."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_chani",
        "options": [
            {
                "text": "Declare coldly that he who can destroy a thing controls a thing, and order the Guild to clear Arrakis orbit.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The senior Guild envoy blanches beneath his cowl as the brutal arithmetic locks shut; without melange their Navigators go blind, leaving every Great House fleet marooned in the dark.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "The taller representative snarls that no sane ruler would murder his own golden goose, daring you to prove your ultimatum is more than desperate desert theater before the Emperor.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "Your stark axiom terrifies the Guild into stillness, yet Chani's fingers tighten around her crysknife hilt in quiet horror that you would even threaten the death of Shai-Hulud.",
                        "next": "b1_a12_e12",
                    },
                ],
            },
            {
                "text": "Offer the Guild guaranteed melange quotas in exchange for immediate transport neutrality and CHOAM restructuring.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Speaking the pragmatic dialect of spice tonnage steadies the younger envoy, who rapidly calculates that an Atreides monopoly beats total Navigator extinction across every star lane.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "Shaddam laughs bitterly at your merchant tone, warning the Guild that once they bargain with a spice-hostage taker, every contract in the Imperium becomes worthless parchment.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "While the envoys weigh your quota terms, their covert glance toward each other reveals they already plan to bankroll synthetic spice research the instant they leave this hall.",
                        "next": "b1_a12_e10",
                    },
                ],
            },
            {
                "text": "Call Chani forward with the sealed courier tube confirming your southern sietch teams stand ready at the pre-spice blow.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani breaks the wax seal without blinking, displaying verifiable Fremen coordinates that convince both Guild envoys your Fedaykin will obey a death-order before blinking twice.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "One Guild agent accuses you of bluffing with forged sietch ciphers, testing whether Chani's fierce stance hides reluctance to poison the sacred Maker of her own homeland.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "Chani executes your signal flawlessly before the Emperor's court, yet the private ache in her dark eyes asks whether winning the universe justifies holding Arrakis's soul at knifepoint.",
                        "next": "b1_a12_e11",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Force the envoys to test the time-nexus themselves and witness the black void where your threat becomes fact.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Both Guild agents flinch as they touch their own shallow spice-trance and hit a solid wall of annihilation, realizing you possess the terrifying nerve to trigger the chain reaction.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "The older agent gasps and stumbles backward against a fallen pillar, cursing you as a mad oracle whose sight threatens to blind every Navigator tank in the Known Universe.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "Proving your resolve inside their prescient vision breaks the Guild's spine instantly, yet you feel the same cold lock snap tighter around your own chest as every gentler future collapses.",
                        "next": "b1_a12_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e03",
        "title": "The Navigators' Blind Horizon",
        "prose": (
            "Sweat beads along the gray collars of the Spacing Guild emissaries as they murmur urgently into "
            "sleeve-transmitters linked to orbital steersmen. For ten millennia the Guild steered empires by "
            "glimpsing safe corridors ahead, never daring to walk into darkness. Today your awakened prescience "
            "casts an opaque wall across every probability line radiating from Arrakeen. High above the storm "
            "dust, Great House battle frigates wait inside Heighliner bays for permission to descend—and the "
            "Guild cannot see whether landing brings conquest or extinction."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Exploit their terror of the unseen nexus by demanding immediate recall of every Landsraad armada in orbit.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Paralyzed by the sheer blackness ahead of this room, the Guild envoys transmit the recall cipher on trembling fingers, stranding the Great Houses' armies helplessly inside their holds.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "The junior envoy protests that defying fifty Great Houses will fracture Guild neutrality forever, stalling for precious minutes while orbital commanders scream over encrypted tight-beams.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "By weaponizing their fear of blindness, you win orbital supremacy without firing another shot, yet Jessica silently notes that you have just taught the Guild why they must someday conspire against you.",
                        "next": "b1_a12_e13",
                    },
                ],
            },
            {
                "text": "Allow a single neutral Landsraad observer shuttle to land under truce so the Guild saves face before the Imperium.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Offering a narrow face-saving concession eases the Guild's panic, allowing their steersmen to frame capitulation as lawful mediation under the Great Convention rather than humiliating surrender.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "Several Fremen naibs mutter angrily at allowing any off-world shuttle onto the Arrakeen plain, suspecting the Guild will smuggle Sardaukar reinforcements beneath diplomatic emblems.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "The Guild gladly grasps your diplomatic fig leaf, yet Jessica's practiced Bene Gesserit eye catches the envoys using the open shuttle channel to whisper warnings toward Wallach IX.",
                        "next": "b1_a12_e11",
                    },
                ],
            },
            {
                "text": "Mock the Guild's safe-path addiction and challenge their steersmen to step blindly into an unmapped future.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your indictment hits the deepest flaw of Guild civilization: creatures bred to avoid every hazard cannot gamble against a Fremen warlord who embraces the abyss with open eyes.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "Stung by your contempt, the senior representative hisses that empires rise and rot in decades while the Guild endures by choosing the safe track—even if that track demands your death.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "Your taunt silences the envoys completely, yet an icy irony chills your own spine: you despise their obsession with safe futures even as your own visions begin narrowing into a single track.",
                        "next": "b1_a12_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Recite the exact fuel reserves, fold-space fees, and spice consumption rates of every Heighliner overhead.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Listing their confidential tonnage margins down to the last gram shatters the Guild's mystique, proving your Mentat calculus already commands the economic arteries of interstellar travel.",
                        "next": "b1_a12_e11",
                    },
                    {
                        "text": "Both envoys stiffen in alarm at your impossible accuracy, accusing you of suborning CHOAM auditors while desperately recalculating how many days of reserve melange their tanks still hold.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "Your flawless audit breaks their bargaining posture instantly, yet Jessica realizes with quiet unease that a ruler who reduces starfaring houses to ledgers invites secret knives from every corner of space.",
                        "next": "b1_a12_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e04",
        "title": "Silence for the Truthsayer",
        "prose": (
            "\"Never mistake an elder's habit of command for immunity against the discipline she forged.\" "
            "—from Collected Sayings of Muad'Dib by the Princess Irulan. "
            "Reverend Mother Gaius Helen Mohiam shoves past Shaddam's shaken guards, black aba robe snapping "
            "like storm canvas as she points a gnarled finger at young Alia standing beside Baron Harkonnen's corpse. "
            "\"Abomination!\" the old Truthsayer shrieks, pitching her rasping Bene Gesserit cadence to stampede "
            "the superstitious courtiers and fracture your hold on the conquered room."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_alia",
        "options": [
            {
                "text": "Step between Mohiam and Alia with bare steel drawn, claiming your sister under Atreides blood protection.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your protective stance stills the panicked whispers around Alia while the child laughs softly in adult cadence, reassured that her brother will not yield her to Wallach IX executioners.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "Mohiam spits at your feet despite the blade, warning the entire assembly that a pre-born child carries unguarded legions of dead voices waiting to devour an empire from within.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "Defending Alia cements fierce loyalty from your sister today, yet Jessica's haunted sidelong stare acknowledges that Mohiam's cruel verdict carries a grain of terror nobody wants to name.",
                        "next": "b1_a12_e14",
                    },
                ],
            },
            {
                "text": "Let Lady Jessica answer her former teacher in measured Bene Gesserit code before the Emperor's court.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica meets Mohiam's venom with serene Reverend Mother poise forged in Sietch Tabr's agony, matching her old mentor gaze for gaze until Mohiam's righteous fury falters.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "Mohiam turns her blistering wrath onto Jessica for bearing a son in defiance of orders, turning the conquered hall into a bitter schism between Sisterhood orthodoxy and desert heresy.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Watching the two Reverend Mothers duel in clipped allusions buys you time, yet Alia's sharp smirk reveals she already hears the old crone's terror echoing inside her own shared memories.",
                        "next": "b1_a12_e12",
                    },
                ],
            },
            {
                "text": "Remind Mohiam calmly of the gom jabbar box on Caladan and ask which of you stands animal today.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking the secret nerve-induction test drains the color from Mohiam's sunken cheeks, reminding Shaddam's startled retainers that this old woman once judged you and failed to foresee your triumph.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Mohiam draws herself tall and retorts that passing one box of pain never proved a boy could govern a Jihad, daring you to prove your humanity while blood coats the tiles.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "Your quiet callback wins a sharp triumph over your old tormentor, though Alia murmurs that even now Mohiam's sleeve hides another poisoned needle waiting for an unguarded heartbeat.",
                        "next": "b1_a12_e13",
                    },
                ],
            },
            {
                "text": "[VOICE] Drive a single razor-pitched command of \"Silence!\" straight into Mohiam's nervous ganglia until she drops mute.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The syllable cracks like breaking stone; Mohiam's jaw snaps shut against her will, staggering her two paces back in shocked disbelief that a man wields the supreme register of the Voice.",
                        "next": "b1_a12_e12",
                    },
                    {
                        "text": "Though your Voice clamps her throat shut for five agonizing heartbeats, Mohiam's furious glare burns like acid, promising that Wallach IX will spend generations hunting a weakness in your bloodline.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Silencing the Emperor's Truthsayer sends a shudder of religious terror through every courtier present, while Alia claps softly in uncanny delight at watching the Sisterhood's proudest elder broken.",
                        "next": "b1_a12_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e05",
        "title": "The Truthsayer's Broken Leash",
        "prose": (
            "In the taut stillness after Reverend Mother Mohiam regains her breath, she lowers her voice to a "
            "serpent hiss meant for your ears and Lady Jessica's alone. She speaks of ninety generations of "
            "carefully braided bloodlines shattered by Jessica's love for Duke Leto, and hints darkly at the "
            "Harkonnen blood shared by you, your mother, and the slain Baron cooling across the floor. "
            "Beside the dais, Princess Irulan leans subtly closer, hungry for any secret capable of explaining "
            "how one boy unmade an empire."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Own your Harkonnen blood openly in a low murmur and declare that Atreides will, not pedigree, forged Muad'Dib.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripping away Mohiam's prized shame leaves the Truthsayer empty-handed, while Jessica exhales softly in gratitude that you refuse to let dead ancestors define the house you built.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "Mohiam's thin lips curl in icy scorn as she warns that blood memory never obeys gallant speeches, predicting the Baron's appetites will yet echo down your lineage.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Your quiet defiance closes the topic before the court, yet Irulan catches two fatal syllables of the whisper and files them behind her polite, watchful golden eyes.",
                        "next": "b1_a12_e15",
                    },
                ],
            },
            {
                "text": "Threaten to publish the Sisterhood's secret breeding ledgers before the entire Landsraad unless Mohiam swears truce.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The prospect of Great Houses learning how Wallach IX manipulates their marriage beds drains every drop of arrogance from Mohiam's face, forcing her into a sullen, guarded bow.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Jessica flashes you a swift warning look: exposing the breeding program might break Mohiam today, yet it would also shatter the fragile alliances keeping Landsraad houses from chaos.",
                        "next": "b1_a12_e15",
                    },
                    {
                        "text": "Mohiam yields outward compliance to guard Sisterhood archives, yet Irulan immediately recognizes how deeply the Bene Gesserit fear your mind—and begins calculating her own survival bargain.",
                        "next": "b1_a12_e13",
                    },
                ],
            },
            {
                "text": "Offer Wallach IX a strict concord protecting Sisterhood schools if they abandon every plot against Arrakis.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cool political offer surprises Mohiam out of pure vendetta, giving Jessica a narrow bridge to negotiate Sisterhood restraint before fanatical Fedaykin demand Wallach IX's ruin.",
                        "next": "b1_a12_e15",
                    },
                    {
                        "text": "Mohiam accepts your terms only as a tactical pause, warning tartly that a Kwisatz Haderach who cannot be controlled remains an existential wound in the Sisterhood's long design.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "Even as Jessica welcomes a restrained truce with her old order, Irulan's fingers tighten on her sash, sensing she is about to become the living wax seal of that treaty.",
                        "next": "b1_a12_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Look down the male-and-female ancestral corridor and tell Mohiam a secret only her dead Mother knew.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Speaking the forgotten private oath from the place the Bene Gesserit cannot look leaves Mohiam trembling in genuine awe, acknowledging at last that the Kwisatz Haderach stands before her.",
                        "next": "b1_a12_e13",
                    },
                    {
                        "text": "Mohiam recoils as if scorched by desert lightning, horrified that the male half of ancestral memory has opened inside a boy she cannot command or predict.",
                        "next": "b1_a12_e15",
                    },
                    {
                        "text": "Reaching into that roaring inner ocean breaks Mohiam's defiance completely, yet Jessica catches the faint tremor in your fingers as ancestral voices clamor to seize the throne through you.",
                        "next": "b1_a12_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e06",
        "title": "Shaddam's Shattered Sardaukar Ledger",
        "prose": (
            "Padishah Emperor Shaddam IV stands immaculate despite the ash coating his gray Sardaukar Burseg uniform, "
            "his red hair streaked with pale dust and his proud Corrino chin lifted over five legions' worth of defeat. "
            "At his elbow, Princess Irulan watches her father's trembling knuckles concealed behind his belt buckle. "
            "Outside the scorched blast-doors, Stilgar's Fedaykin strip golden Lion insignia from captured imperial "
            "standards while Shaddam struggles to grasp how desert savages broke the terror of Salusa Secundus."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Explain plainly that Arrakis's harsh crucible outstripped Salusa Secundus, making every Fremen deadlier than a Sardaukar.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Laying bare the ecological forge of desert survival stuns Shaddam into bitter comprehension, while Stilgar straightens with fierce pride beside the broken imperial standards.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Shaddam rejects the desert comparison with haughty Corrino disbelief, insisting desert treachery, freak storm-luck, and outlawed Family Atomics robbed his elite Sardaukar Bursegs of an honest battlefield.",
                        "next": "b1_a12_e15",
                    },
                    {
                        "text": "Your blunt lesson humiliates the Emperor completely, yet Irulan silently memorizes your words as the opening thesis of a history meant to explain why House Corrino fell.",
                        "next": "b1_a12_e16",
                    },
                ],
            },
            {
                "text": "Indict Shaddam publicly for secretly lending Sardaukar troops to Baron Harkonnen in violation of Landsraad law.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Exposing the unlawful collusion before surviving Great House witnesses strips Shaddam of every shred of legal defense, turning his defeat into an indictment the Landsraad cannot forgive.",
                        "next": "b1_a12_e15",
                    },
                    {
                        "text": "Shaddam's face flushes crimson as he snaps that a Duke who dared unleash atomics against the Shield Wall has no standing to preach the Great Convention to his sovereign.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "Even as the noble captives recoil from Shaddam's exposed crime, Irulan's cool, composed nod shows she already understands her father's guilt leaves her as House Corrino's sole remaining bargaining chip.",
                        "next": "b1_a12_e14",
                    },
                ],
            },
            {
                "text": "Order captured Sardaukar wounded treated with Fremen water-sparing care rather than executed on the Arrakeen plain.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Showing measured Atreides chivalry toward beaten soldiers startles Shaddam's surviving officers into lowered gaze, softening the hatred that would otherwise ignite endless guerrilla reprisals.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "Stilgar obeys your order with tight jaw, yet whispers that sparing Salusan butchers violates blood-debt owed for the southern sietches raided during the storm.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Your mercy wins quiet admiration from Irulan, though the surviving Sardaukar captains exchange dark glances—mistaking Atreides restraint for hesitation they might exploit if Feyd prevails.",
                        "next": "b1_a12_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Demonstrate with crisp arithmetic why the Shield Wall blast spared cities while nullifying every Landsraad counter-claim.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Proving your Family Atomics breached natural rock rather than human targets dismantles Shaddam's legal trap on the spot, leaving the Padishah Emperor politically checkmated before every witness.",
                        "next": "b1_a12_e14",
                    },
                    {
                        "text": "Shaddam snarls that legal hair-splitting will not appease Great Houses who fear any Duke willing to crack planetary bedrock, warning that your victory invites endless orbital coalitions.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "Your razor-clean legal logic silences the Emperor's advisors instantly, yet Stilgar's uneasy frown reflects how swiftly Atreides statecraft begins eclipsing the simple honesty of the desert.",
                        "next": "b1_a12_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e07",
        "title": "Chani's Blade at the Dais",
        "prose": (
            "Near the splintered columns of the Imperial hall, Chani keeps her milky crysknife angled low along "
            "her forearm, eyes moving from Princess Irulan's pearl-trimmed gown to the trembling water-rich "
            "nobles huddled behind Shaddam's chair. Fedaykin death-commandos line every shattered embrasure, "
            "their blue-within-blue stares locked on you with hungry expectation. After years of sand, thirst, "
            "and your murdered firstborn son Leto, one lift of your chin would let them wash the gilded floor "
            "red in revenge."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Draw Chani to your side openly and command the Fedaykin to sheathe blades until Kanly and treaty are settled.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's fierce tension melts just enough to step beside you as an equal partner, while Stilgar signals the death-commandos to lower their blades in disciplined desert obedience.",
                        "next": "b1_a12_e15",
                    },
                    {
                        "text": "Several young Fedaykin who lost families in the southern raid mutter darkly as they slide crysknives home, struggling to understand why Muad'Dib stays their vengeance on the threshold of victory.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "Placing Chani beside you honors Sietch Tabr before the defeated Imperium, yet the sharp narrowing of Irulan's gaze warns that imperial politics will test that devotion mercilessly.",
                        "next": "b1_a12_e09",
                    },
                ],
            },
            {
                "text": "Speak your slain infant son Leto's name aloud so the Emperor understands the blood price waiting in this room.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming your murdered child drops a chill of terrible gravity across the dais; Chani stands tall beside you in shared grief as even Shaddam looks away from the accusation.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "A roar of \"Ya Hya Chouhada!\" erupts from the Fedaykin ranks, surging two paces forward until you must raise both palms to prevent an immediate massacre of the captive court.",
                        "next": "b1_a12_e09",
                    },
                    {
                        "text": "Your grief binds the Fremen legions to your heartbeat like wildfire, yet Chani squeezes your wrist in sudden fear as she hears the roaring hunger of a galaxy-wide Jihad inside their chant.",
                        "next": "b1_a12_e15",
                    },
                ],
            },
            {
                "text": "Assign Chani and Stilgar to guard the rear blast-doors against hidden Sardaukar or Guild treachery.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trusting your two truest desert comrades with the hall's perimeter turns their fury into razor alertness, sealing off any covert escape route before Shaddam's aides can slip away.",
                        "next": "b1_a12_e09",
                    },
                    {
                        "text": "Chani flares briefly at being sent from the center of the dais, asking in rapid Chakobsa whether you already feel ashamed of a Fremen woman standing beside Corrino velvet.",
                        "next": "b1_a12_e15",
                    },
                    {
                        "text": "Securing the exits keeps your back safe for the duels ahead, yet Stilgar catches a subtle glint near the Emperor's left shoulder—a small, quiet nobleman no Fremen scout had noticed.",
                        "next": "b1_a12_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e08",
        "title": "The Guild's Trembling Kneel",
        "prose": (
            "Inside the smoke-hazed hall, the senior Spacing Guild emissary listens to one final crackling burst "
            "from his orbital link, then removes his tinted spectacles with shaking fingers. The naked blue-black "
            "stain of lifelong melange dependency gleams in his eyes. Behind him, the Great Houses' radio channels "
            "drop into stunned static as Heighliners begin powering up for withdrawal. Without a single orbital "
            "shot fired, the iron monopoly that carried humanity across the stars bends its knee to the dust of Arrakis."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Command the Guild to strip imperial transport rights from any Great House that refuses your summons.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Guild envoys bow stiffly and encode your quarantine decree at once, locking every rebellious fief onto its own homeworld by the sheer pinch of spice-dependent spaceflight.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "The younger envoy warns in a cracked voice that choking interstellar trade will trigger desperate planetary uprisings, forcing your Fremen armies to cross space in blood.",
                        "next": "b1_a12_e09",
                    },
                    {
                        "text": "Seizing the transport choke-point breaks imperial resistance overnight, yet Irulan observes calmly that making the Guild your terrified servant guarantees they will fund every secret enemy you ever earn.",
                        "next": "b1_a12_e10",
                    },
                ],
            },
            {
                "text": "Swear before the hall that Arrakis's worms will remain unharmed if the Guild honors strict non-interference.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Breathing visibly easier at your pledge to protect the desert cycle, the Guild emissaries seal the non-interference accord and clear every Corrino assault craft from low orbit.",
                        "next": "b1_a12_e09",
                    },
                    {
                        "text": "Emperor Shaddam scoffs bitterly that your mercy costs nothing once the knife has already worked, urging the envoys never to trust a desert prophet's oath.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "Your ecological vow restores calm to the trade lanes, yet the Guild envoys quietly note your reluctance to kill Shai-Hulud—filing away the exact moral boundary they might test tomorrow.",
                        "next": "b1_a12_e16",
                    },
                ],
            },
            {
                "text": "Demand the Guild open their secret weather-satellite ledgers and end their ancient bribe over Arrakis's skies.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Acknowledging the covert Fremen spice tributes surprises even Shaddam, forcing the Guild to hand over full orbital sovereignty so Arrakis's skies belong to desert people at last.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "The senior representative bristles at seeing confidential Guild arrangements aired before House Corrino, warning that revealing secret sietch ledgers endangers neutral brokers on both sides.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "Claiming the skies fulfills Liet-Kynes's dream of a free Arrakis, yet Irulan's cool eyes notice how swiftly the ecological transformation of Dune will collide with the spice monopoly itself.",
                        "next": "b1_a12_e09",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the Guild's narrow track ahead and name the exact Heighliner captain already preparing to defect.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Hearing a classified Navigator identifier spoken aloud from thin air shatters the envoys' last shred of composure; both drop to their knees and yield total command of the Arrakis corridor.",
                        "next": "b1_a12_e16",
                    },
                    {
                        "text": "The senior emissary shudders as if stared through by a furnace, gasping that no human mind should read orbital coordinates through storm static without a melange tank.",
                        "next": "b1_a12_e10",
                    },
                    {
                        "text": "Your flawless demonstration seals Guild obedience for a generation, yet the blinding clarity leaves an eerie void at the corner of your vision—one quiet man beside Shaddam whom your sight cannot touch.",
                        "next": "b1_a12_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e09",
        "title": "The Killer Beside the Throne",
        "prose": (
            "\"An oracle fears no blade he has already watched in dreams; he fears only the quiet stranger "
            "whose shadow leaves no mark upon tomorrow.\" —from Private Notes on Arrakeen by the Princess Irulan. "
            "Emperor Shaddam IV turns desperately toward a slight, ferret-faced nobleman hovering in unobtrusive "
            "dark velvet at his left elbow. Count Hasimir Fenring hums a faint \"hmmm-ah\" behind thin lips. "
            "Shock jolts your spine: across every prescient corridor you ever walked, this killer never existed. "
            "He is a blind spot made flesh."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Drop into Weirding combat balance and track Fenring's hip rotation purely by eye without trusting prescience.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Abandoning the crutch of oracle sight sharpens your mortal reflexes to razor clarity; Fenring's narrowed eyes flicker with quiet professional respect as he measures your poised weight.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Even with sharp Weirding discipline, your muscles ache from the storm battle while Fenring looks terrifyingly fresh, coiled like a desert viper waiting for his Emperor's single word.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Meeting the blind spot on human terms steadies your pulse, yet Jessica whispers under her breath that Count Fenring is the deadliest duelist in the Imperium and knows no mercy.",
                        "next": "b1_a12_e19",
                    },
                ],
            },
            {
                "text": "Address Count Fenring by name and acknowledge aloud that he stands unseen inside the nexus of time.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of startled kinship crosses Fenring's narrow face; for the first time in his life, another soul perceives the exact genetic exile that made him an invisible assassin.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Shaddam snaps impatiently at your cryptic talk and barks for Fenring to draw steel at once, fearing your silver Atreides tongue will unnerve his oldest confidant.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Naming his invisibility halts Fenring's hand half a beat short of his hilt, planting a seed in your mind that three thousand years hence will bloom into the secret of hiding humanity from prescience.",
                        "next": "b1_a12_e17",
                    },
                ],
            },
            {
                "text": "Signal your Fedaykin archers to lock crosshairs on Fenring's throat rather than risk an unseen duel.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Six maula pistols click into line across the dais, forcing Shaddam to swallow his strike order while Fenring folds his manicured hands behind his back with wry amusement.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Fenring's dry chuckle cuts through the click of safeties; he reminds the hall softly that an Emperor-to-be who hides behind bodyguards against one small man loses Kanly honor forever.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Calling in Fremen fire keeps your blood off the tiles, yet Jessica watches the uneasy murmur ripple among your own naibs—desert warriors wonder why Muad'Dib flinched from a courtier.",
                        "next": "b1_a12_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Read the distorted edges around Fenring's void and realize he is a failed Kwisatz Haderach brother.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Mapping the negative silhouette where visions bend around him unveils the Sisterhood's hidden near-miss, filling you with a sudden profound pity that Fenring reads cleanly in your eyes.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Pressing your sight against his prescient blankness sends a lance of migraine behind your temples, warning that even the brightest oracle can bleed when colliding with true contingency.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Understanding Fenring's tragic kinship disarms his murderous intent before steel clears leather, while Jessica realizes with quiet dread that the Bene Gesserit bred two lonely monsters instead of one.",
                        "next": "b1_a12_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e10",
        "title": "A Genetic Eunuch's Recognition",
        "prose": (
            "\"Kill him, Hasimir!\" Emperor Shaddam IV's command cracks through the hall like a broken riding crop. "
            "Count Fenring steps clear of the imperial carpet, his slight shoulders relaxing into the deadly economy "
            "of a master killer who has ended forty noble rivals without spilling a drop on his cuffs. "
            "Your eyes lock onto his dark, haunted stare across six paces of scarred plaz. Behind the Emperor, "
            "Lady Jessica holds her breath and Princess Irulan presses a gloved knuckle against her trembling lips."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Meet Fenring's gaze without raising your crysknife, letting him see your shared loneliness as Sisterhood instruments.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Deep compassion flickers between you without a word spoken; Fenring's fingers unclench beside his belt as he recognizes the only living brother who truly comprehends what the Sisterhood carved out of him.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Shaddam screams that mercy is a trick and shoves Fenring's shoulder toward you, straining the lifelong friendship between Emperor and assassin to its breaking point.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Your silent appeal spares both of you a fatal clash, yet Jessica notes sharply that leaving an unseen assassin alive means one blind spot will roam the Imperium beyond your visions.",
                        "next": "b1_a12_e20",
                    },
                ],
            },
            {
                "text": "Remind Fenring that killing you will trigger your Fedaykin's Water of Death and starve his wife Margot's world.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking Lady Margot Fenring's quiet devotion steadies the Count's deadly calculus at once; he refuses to condemn the one woman he loves to a dark, starless collapse.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Fenring's eyes go cold as winter flint at hearing his wife's name used as leverage, his humming cadence dropping an octave as his fingers hover inches from a poisoned stiletto.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Your threat stays Fenring's blade, yet Irulan recognizes the subtle shift in Jessica's posture: Lady Margot has already been playing her own secret Bene Gesserit game with Feyd-Rautha.",
                        "next": "b1_a12_e18",
                    },
                ],
            },
            {
                "text": "Accept the challenge cleanly and invite Fenring into the ring under formal Kanly if he still serves Corrino.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unblinking willingness to die on open ground honors the warrior beneath the courtier; Fenring inclines his head gravely, deciding he will not butcher an equal for a fallen throne.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Jessica's throat tightens in quiet alarm as Fenring tests the balance of his heel, measuring the exact quarter-second needed to cross six paces before your tired arm can parry.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Offering an honest duel strips away Shaddam's desperate coercion, yet Irulan watches in sorrow as her father realizes even his truest friend sees House Corrino's reign has already ended.",
                        "next": "b1_a12_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a soft, intimate harmonic beneath Shaddam's shouting to remind Fenring that his will belongs only to himself.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your gentle vocal key slips past Fenring's assassin conditioning without provoking pride, anchoring his quiet choice to lower his hands and defy the Emperor's furious command.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Trained by Lady Margot against Sisterhood cadence, Fenring catches the subtle Voice inflection instantly and smiles a tight, dangerous smile that warns you never to try coercing him again.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "The quiet resonance turns Fenring aside from bloodshed, yet Jessica glimpses a dangerous lesson forming in Irulan's mind about how subtly Atreides Voice can steer even trained killers.",
                        "next": "b1_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e11",
        "title": "Fenring's Silent Refusal",
        "prose": (
            "\"No, Majesty,\" Count Hasimir Fenring murmurs at last, his voice stripped of courtly stutter and "
            "filled with an unexpected, austere dignity. Emperor Shaddam IV's open palm cracks violently across "
            "his oldest friend's cheek, raising an angry crimson welt across the pale skin. Fenring neither "
            "flinches nor raises a finger to touch his face; he simply bows to the shattered majesty of House "
            "Corrino and steps back into the shadows. Beside you, Chani watches in disbelief while Princess Irulan "
            "blinks back fierce tears."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Offer Count Fenring a quiet Fremen salute of respect and pledge safe exile beside Shaddam when treaty concludes.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fenring returns your desert nod with a grave tilt of his chin, while Irulan's rigid shoulders ease fractionally at seeing her father's loyal companion granted honorable exile rather than a headsman.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Chani warns softly in Chakobsa that a killer who refuses his own master once remains an unreadable blade, urging you to keep Fenring under desert guard until he leaves Arrakis.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Honoring Fenring's refusal plants an unspoken debt between two lonely heirs of the Sisterhood, though Shaddam's humiliated glare promises that Corrino pride will fester on Salusa Secundus.",
                        "next": "b1_a12_e21",
                    },
                ],
            },
            {
                "text": "Use Shaddam's slap to turn the remaining Corrino nobles against a tyrant who strikes his truest friend.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A sharp murmur of revulsion ripples through the captive imperial retinue as they witness their sovereign's petty fury, eroding the last sentimental loyalty binding them to Shaddam's throne.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Irulan steps subtly in front of her shaken father with chilled composure, reminding you that breaking a defeated Emperor's dignity in public gains you enemies across every proud Great House.",
                        "next": "b1_a12_e21",
                    },
                    {
                        "text": "Exploiting the scene cements your command over the wavering courtiers, yet Chani turns her gaze away in quiet discomfort at how swiftly you wield palace cruelties like a native courtier.",
                        "next": "b1_a12_e19",
                    },
                ],
            },
            {
                "text": "Keep silent and memorize every cadence of Fenring's refusal as proof that even iron prophecy can be defied.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding quiet reverence for the unpredicted mercy restores a spark of humility inside your prescient trance, proving a single free human refusal can rewrite a blood-soaked future.",
                        "next": "b1_a12_e21",
                    },
                    {
                        "text": "Your reflective pause leaves a vacuum on the floor that an eager Harkonnen heir steps swiftly to fill, forcing your focus back from philosophy to gleaming poisoned steel.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Chani touches your forearm to ground you in the present hall, sensing how deeply this quiet blind spot has shaken your belief that every fate lies carved in stone.",
                        "next": "b1_a12_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e12",
        "title": "Kanly Proclaimed on the Plaz",
        "prose": (
            "Into the ringing silence left by Fenring's withdrawal strides Feyd-Rautha Harkonnen—bare-headed, "
            "black curls gleaming with oil, dark eyes dancing with the predatory relish of Giedi Prime's arena pits. "
            "He steps lightly past his uncle's cooling corpse, lifts twin black-handled blades, and speaks the formal "
            "forms of Kanly under the Great Convention. \"I demand the right of vengeance for House Harkonnen!\" "
            "he calls, smiling toward the shaken Emperor. \"One unshielded duel—Atreides blood against mine, "
            "with the Lion Throne watching.\""
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Accept Feyd-Rautha's Kanly immediately in your own person so neither Fremen nor Landsraad can question your nerve.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp acceptance ignites fierce approval across the Fremen ranks while Stilgar clears the center tiles, locking Feyd's theatrical challenge inside unforgiving desert combat law.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Gurney Halleck lunges half a pace forward pleading to claim the Harkonnen puppy himself, forcing you to bark him down while Feyd's mocking grin widens across the circle.",
                        "next": "b1_a12_e21",
                    },
                    {
                        "text": "Stepping forward yourself satisfies both Great Convention and sietch honor, yet a cold prescient shimmer warns you that if you fall here, your Fedaykin will burn the universe in your name anyway.",
                        "next": "b1_a12_e22",
                    },
                ],
            },
            {
                "text": "Demand formal inspection of Feyd's weapons and harness for hidden poisons before acknowledging his right of Kanly.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking the Convention's poison-inspection clause catches Feyd off-stride for a heartbeat, allowing Chani and Stilgar to scrutinize his twin daggers before the Emperor's embarrassed eyes.",
                        "next": "b1_a12_e21",
                    },
                    {
                        "text": "Feyd sneers loudly that an Atreides Duke trembles like a clerk over steel assays, winning spiteful laughter from Corrino courtiers while concealing his true trap far below his belt buckle.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "The hasty check clears his main hilt while missing a tiny mechanical spring sewn along his left hip, proving that Harkonnen guile thrives inside the margins of lawful inspection.",
                        "next": "b1_a12_e20",
                    },
                ],
            },
            {
                "text": "Remind Feyd coldly that his own uncle lies dead by Alia's needle and offer him immediate surrender in chains.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming the Baron's humiliating end rattles Feyd's glossy arena poise, replacing his smooth smile with a flash of raw, careless rage that dulls his tactical patience.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "Feyd laughs harshly and spits toward his dead uncle's robe, declaring himself Baron Harkonnen now and insisting only Atreides blood can settle the ancient feud between your houses.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Offering mercy before the circle earns a stunned glance from Shaddam's nobles, yet Stilgar mutters grimly that Fremen law allows no mercy once a rival names you on the mat.",
                        "next": "b1_a12_e21",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Study Feyd's ankle pivot and shoulder asymmetry to map his arena habits before either blade rises.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "In two calm breaths you spot the faint favoring of his left knee and the practiced habit of fighting drugged gladiators, giving you the exact tempo needed to dismantle his flashiest lunges.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Feyd catches your clinical appraisal and shifts into a low, unorthodox crouch taught by his secret swordmasters, proving he is far deadlier than a pampered arena showman.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "Your prana-bindu scan detects a subtle metallic stiffness along his hip seam—confirming a concealed spring weapon even before he steps into the chalked ring.",
                        "next": "b1_a12_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e13",
        "title": "The Circle of Unshielded Blades",
        "prose": (
            "\"When two blades enter an unshielded ring before a falling throne, every watcher sees not two men "
            "but two empires testing whose pulse breaks first.\" —from Arrakis Awakening by the Princess Irulan. "
            "You unbuckle your Holtzman shield belt and drop it into Chani's outstretched palm, drawing the milky "
            "crysknife that hums faintly with dry static. Across four paces of dusty plaz, Feyd-Rautha strips away "
            "his cape to reveal a lean, scarred torso and twin Emperor-forged blades—one long steel, one short "
            "black dirk shimmering faintly with oily sheen."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_chani",
        "ally": "char_harkonnen",
        "options": [
            {
                "text": "Speak the Fremen amtal blessing—may thy knife chip and shatter—and open with a swift desert low-line cut.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sacred Fremen cadence electrifies the Fedaykin circle while your unshielded snap-cut forces Feyd backward two paces, robbing him of the theatrical first lunge he craved.",
                        "next": "b1_a12_e21",
                    },
                    {
                        "text": "Feyd mocks the desert prayer with a wicked trill and parries cleanly on his longer blade, nicking the edge of your stillsuit sleeve to draw gasps from Shaddam's court.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "Chani stiffens in fierce pride at hearing sietch combat law ring through the Imperial hall, though she catches Feyd's eyes flicking strangely toward the darkened dirk in his left hand.",
                        "next": "b1_a12_e17",
                    },
                ],
            },
            {
                "text": "Circle slowly with Duncan Idaho's classic Atreides swordmaster guard to bait Feyd into overcommitting his reach.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honoring Duncan's clean Caladan footwork steadies your breath after the desert storm, exposing the flamboyant waste inside Feyd's circular blade-flourishes as he hunts an opening.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "Recognizing the formal Ginaz school stance from his own training pits, Feyd feints high with effortless speed and drives you hard toward the slippery crimson steps of the dais.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Your poised guard impresses Shaddam's surviving Bursegs with classic ducal discipline, yet Feyd's wolfish smile warns you that an arena killer fights dirty when elegance stalls.",
                        "next": "b1_a12_e21",
                    },
                ],
            },
            {
                "text": "Exchange a glance with Chani to confirm whether Feyd's left dirk smells of soporific or lethal Harkonnen toxin.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's subtle two-finger Fremen sign confirms the oily sheen is drugged sleep-venom—not fatal outright, yet potent enough to slow your blade arm by a lethal half-second.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Glancing even a fraction of a heartbeat toward Chani invites Feyd's explosive forward slash, forcing you into a desperate back-roll across grit-strewn tiles to escape disembowelment.",
                        "next": "b1_a12_e21",
                    },
                    {
                        "text": "Learning the black dirk holds sleep-poison lets you guard that flank, though Feyd catches your glance and whispers smugly that your desert woman cannot save you from his true surprise.",
                        "next": "b1_a12_e22",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Vanish half a step inside Feyd's peripheral vision using prana-bindu sprint velocity to test his reflexes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You blur across three paces faster than human sight can track, scoring a bright crimson warning line across Feyd's ribs that drains the arrogant grin from his pale face.",
                        "next": "b1_a12_e21",
                    },
                    {
                        "text": "Feyd's sheer animal instinct drags his short dirk up just in time to deflect your lunge, sparks spitting between crysknife and Imperial steel as he snarls in thrilled fury.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Your blistering Weirding burst leaves every courtier breathless in superstitious awe, yet Chani notices your sudden shallow inhale—revealing how heavily the storm battle still taxes your lungs.",
                        "next": "b1_a12_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e14",
        "title": "The Poisoned Hip-Spur and the Hidden Word",
        "prose": (
            "Steel grinds against crysknife at chest height, forcing your faces inches apart until you smell spiced "
            "sweat and Giedi Prime pomade on Feyd-Rautha's breath. He laughs softly as his left dirk slides along your "
            "guard, its oiled edge grazing your forearm with a sudden icy burn of soporific drug. Across the ring, "
            "Lady Jessica's lips form one silent warning: Lady Margot Fenring planted the Bene Gesserit paralysis "
            "trigger \"Uroshnor\" deep inside Feyd's psyche. One spoken syllable would freeze him helpless."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_harkonnen",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Refuse the Sisterhood's planted kill-word outright and burn the soporific poison clean with Weirding metabolism.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing to win by a breeding-mistress's trick, you channel prana-bindu chemistry through your veins to neutralize the drowsy drug, slamming Feyd backward with pure earned Atreides steel.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "Transmuting the venom mid-clinch costs two precious seconds of blurred balance; Feyd seizes the stagger to kick your shin raw and slash dangerously close beneath your throat.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Spurning the secret word fills Jessica with conflicted awe—she watches you discard the Sisterhood's safety net even as Feyd's hip-mechanism clicks with hidden metal.",
                        "next": "b1_a12_e18",
                    },
                ],
            },
            {
                "text": "Whisper the bare opening syllable of \"Uroshnor\" only enough to test whether Margot's conditioning still holds.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A split-second spasm locks Feyd's right shoulder blade at the half-whispered sound, letting you tear free from his poisoned clinch without stealing an entire honorable victory.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Feyd's eyes flare with feral recognition and rage at sensing witch-conditioning inside his own skull; tearing free of the tremor, he attacks with reckless, blinding ferocity.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Testing the hidden trigger wins you breathing room, yet Jessica lowers her eyes in quiet sorrow—knowing that once an Emperor tastes Bene Gesserit shortcuts, he rarely forgets their sweetness.",
                        "next": "b1_a12_e22",
                    },
                ],
            },
            {
                "text": "Cry out \"Treachery!\" before the Emperor and Landsraad envoys to expose the soporific oil coating Feyd's blade.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding your numbed forearm aloft for Shaddam's court exposes the blatant Kanly violation at once, stripping Feyd of every ounce of noble sympathy before you drive him back.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Feyd sneers loudly that a desert mystic invents excuses when cut by superior steel, pressing his assault before the shaken judges can halt the circle.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "Calling out the poison shames House Corrino's court into stunned silence, yet Feyd's icy grin signals he never cared about Landsraad judges—only about putting you cold on the tiles.",
                        "next": "b1_a12_e17",
                    },
                ],
            },
            {
                "text": "[VOICE] Utter the full Bene Gesserit command \"Uroshnor!\" at exact resonant frequency to shatter Feyd's nerve reflex.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The trigger strikes like lightning along Feyd's spine, freezing his blade arm rigid in mid-air for two devastating heartbeats while he stares in helpless terror at his own mutinous flesh.",
                        "next": "b1_a12_e22",
                    },
                    {
                        "text": "Though the compulsion locks his wrist momentarily, Feyd bites his own tongue bloody to break the trance early and lunges wild-eyed, hating you ten times deeper for humiliating him.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Using Margot's leash spares your blood without a scratch, yet Jessica's chilled glance reminds you that the Sisterhood's invisible chains just proved stronger than Fremen amtal honor.",
                        "next": "b1_a12_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e15",
        "title": "The Arena Gladiators' Feint",
        "prose": (
            "Feyd-Rautha drops abruptly into a low crouch learned from a hundred rigged blood-bouts on Giedi Prime, "
            "feinting high with his Imperial longblade while snapping his left hip forward. A needle-thin poisoned "
            "flip-dart springs from his belt seam aimed straight at your femoral artery. Simultaneously your prescient "
            "sight fractures into seven blinding ghosts of yourself bleeding out across Shaddam's mosaic floor while "
            "Chani screams and Fedaykin storm the dais in unstoppable, mindless Jihad."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_chani",
        "options": [
            {
                "text": "Pivot directly inside the arc of the longblade and smash Feyd's hip-spur aside with your crysknife pommel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stepping toward danger instead of retreating ruins Feyd's practiced arena spacing; your heavy bone pommel snaps the hidden needle cleanly in two with a sharp metallic ring.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Your close-in lunge deflects the fatal dart by a finger's width, yet Feyd's returning elbow slams hard against your collarbone and sends both of you skidding across loose dust.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Shattering the hidden spur draws an outraged roar from the Fremen circle, while Chani realizes with sudden dread that Feyd nearly unmade the entire future with one cheap mechanic's spring.",
                        "next": "b1_a12_e19",
                    },
                ],
            },
            {
                "text": "Roll backward out of the dart's line and switch the crysknife to your off-hand to scramble Feyd's timing.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tumbling cleanly across the scarred plaz leaves Feyd stabbing empty air while your switched grip breaks his visual rhythm, catching him flat-footed as you spring upright.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Yielding two paces hands Feyd momentum across the center tiles; he vaults forward with laughing cruelty, pinning your back inches from a jagged column stump.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Evading the needle proves desert agility still outlives palace poison, yet the dark shimmer of your seven dead doubles lingers at the rim of your vision like smoke.",
                        "next": "b1_a12_e17",
                    },
                ],
            },
            {
                "text": "Catch Feyd's wrist bare-handed to lock both blades at zero distance and turn the bout into a test of desert grit.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Clamping onto his slick forearm neutralizes both steel reach and belt-spur at once, dragging the pampered na-Baron down into the brutal close-quarters wrestling of Sietch Tabr.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Feyd's knotted arena muscles match your grip tooth for tooth; he twists his hip furiously to rake the poisoned spur across your thigh as both of you crash onto the floor.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Grappling chest-to-chest with your Harkonnen cousin fills your pulse with cold recognition—beneath his cruel sneer beats the same fierce bloodline running inside your own veins.",
                        "next": "b1_a12_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Split the millisecond between hip-click and blade-drop, seizing Feyd's own poisoned wrist to trap him against the floor.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Moving through the micro-second seam with total prana-bindu mastery, you catch the spring-dart mid-thrust and slam Feyd flat onto the tiles with his own treachery pinned millimeters from his skin.",
                        "next": "b1_a12_e17",
                    },
                    {
                        "text": "Feyd bucks violently off the floor with desperate strength, tearing a crimson furrow across your shoulder even as your Weirding lock breaks his left wrist cleanly.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Every vision of your death evaporates in a single flash of bone-dry clarity—yet Chani watches your icy, unhurried precision and shivers at how effortlessly you stepped beyond ordinary humanity.",
                        "next": "b1_a12_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e16",
        "title": "May Thy Knife Chip and Shatter",
        "prose": (
            "Dust rises around your tangled boots as Feyd-Rautha crashes backward against the cracked mosaic floor, "
            "his broken hip-needle clattering across the stone. His long steel blade skitters out of reach, leaving "
            "only the black oiled dirk trembling against your forearm while your milky crysknife hovers beneath the "
            "soft hollow of his jaw. Wide black eyes stare up into yours without a shred of begging—only feral "
            "hatred and dark curiosity. Around the circle, Shaddam freezes, Stilgar holds his breath, and fifty "
            "Fedaykin wait for the ancient Kanly seal."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_harkonnen",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Drive the crysknife cleanly upward beneath Feyd's jaw to fulfill Kanly and end House Harkonnen's bloodline.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "One decisive upward thrust ends the last na-Baron cleanly; Feyd's defiant stare clouds over at once while Stilgar lets out a fierce, low breath of Fremen satisfaction across the silenced hall.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "As your crysknife drinks Harkonnen blood, a wild triumphant howl breaks from the Fremen warriors—shaking the metal rafters with a ferocity that turns Shaddam's remaining nobles chalk-white.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Standing over your slain cousin settles Duke Leto's blood debt forever, yet a strange empty chill whispers through your chest that winning by steel has locked the final bolt on the Jihad.",
                        "next": "b1_a12_e20",
                    },
                ],
            },
            {
                "text": "Break Feyd's dirk-arm and spare his life as a stripped prisoner to prove Atreides rule rises above Harkonnen slaughter.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Snapping his weapon wrist and stepping back alive shocks both Shaddam and the Landsraad witnesses, proving the new master of Arrakis commands mercy even with blood drying on his chest.",
                        "next": "b1_a12_e19",
                    },
                    {
                        "text": "Feyd spits scarlet froth at your boots and snarls that sparing a Harkonnen guarantees your throat will open in the dark, while Stilgar scowls openly at your breach of desert amtal custom.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Keeping Feyd breathing preserves a wild card outside every vision you ever walked, yet Jessica's sharp intake of breath warns that the Bene Gesserit will move heaven and earth to harvest his bloodline.",
                        "next": "b1_a12_e18",
                    },
                ],
            },
            {
                "text": "Grant Feyd a warrior's quick death while whispering quietly that he died well for a grandson of the same blood.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of stunned comprehension softens Feyd's dark eyes in the instant before your blade grants release, sealing the ancient vendetta with solemn dignity rather than ugly cruelty.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "Feyd's dying snarl rejects your quiet kinship outright, twisting awkwardly against your blade so his dark blood splashes your knuckles before Stilgar steps in to pronounce the rite finished.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "Honoring your fallen double in secret steadies your own fractured conscience, yet Stilgar catches the strange tenderness in your posture and wonders what hidden bond linked Muad'Dib to a Harkonnen.",
                        "next": "b1_a12_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Execute the surgical prana-bindu strike that severs Feyd's nerve cord cleanly without spilling a drop on the imperial rug.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Your millimeter-true strike ends the duel with awesome, effortless finality; the entire Great Hall bows its head before a fighter no swordmaster in the Known Universe could survive.",
                        "next": "b1_a12_e18",
                    },
                    {
                        "text": "The sheer inhuman perfection of the kill chills even your loyal Fedaykin into hushed silence, reminding Stilgar that their desert companion has ascended into something terribly beyond mortal steel.",
                        "next": "b1_a12_e20",
                    },
                    {
                        "text": "As you rise unscathed above the fallen na-Baron, Emperor Shaddam's knees visibly buckle—every last hope of House Corrino collapsing the instant your crysknife slips back into its sheath.",
                        "next": "b1_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e17",
        "title": "The Corrino Abdication Charter",
        "prose": (
            "\"Empires rarely end in fire alone; they end in the quiet scratching of a stylus transferring shares, "
            "planets, and pride from trembling fingers to steady ones.\" —from In My Father's House by the Princess Irulan. "
            "You wipe dark blood onto your cloak hem and step up onto the crimson dais where Padishah Emperor Shaddam IV "
            "stands stripped of guards, Guild backing, and champion alike. Beside him, Princess Irulan steadies a "
            "portable ridulian tablet while Guild witnesses wait to authenticate the fall of ten millennia of Corrino rule."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Dictate strict abdication terms: Shaddam exiled to Salusa Secundus, CHOAM directorships transferred, and Arrakis named capital.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your airtight imperial charter leaves Shaddam no legal loophole; his proud fingers shudder as he presses the Golden Lion signet into the seal, formally elevating House Atreides above every throne.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Shaddam refuses at first to watch Salusa Secundus turned into a soft garden prison, forcing Irulan to lay a gentle, imploring hand on her father's sleeve before he signs.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Transferring the capital to Arrakis seals your lawful triumph before the Guild observers, yet their silent sidelong exchange warns that centralizing every CHOAM lever invites unified conspiracy.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "Refuse the gilded Padishah title and bind Shaddam to recognize Arrakis as a sovereign, untaxed Fremen protectorate.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving the hollow ceremonial crown intact while stripping Shaddam's teeth over spice astounds the room, preserving Sietch independence without dragging every desert tribe into palace bureaucracy.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Guild envoys protest immediately that splitting imperial sovereignty from melange control will ignite twenty simultaneous succession wars across the Landsraad before the next season turns.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Irulan looks up from her stylus in stunned admiration at your restraint, yet she sees the hungry blaze in your Fedaykin's eyes—zealots who will not easily let their Mahdi decline a throne.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Require the Landsraad and Guild to fund Liet-Kynes's ecological compact across Arrakis's southern basins in the treaty.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Writing the desert's living green dream straight into the Imperial succession covenant honors Kynes and your Fremen kin, turning conquest into an oath to heal a plundered world.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "The senior Guild emissary interrupts in sharp panic, insisting that planting moisture traps across the erg threatens the very worm cycle whose spice sustains interstellar flight.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Irulan inscribes the ecological clauses with quiet fascination, silently recording the exact paradox that will haunt Arrakis for millennia: water brings life to Fremen while killing Shai-Hulud.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "[MENTAT] Restructure CHOAM voting shares and Great House fief guarantees on the spot so rebellion becomes mathematically ruinous.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Rebalancing dividend ratios across forty major houses in three minutes stuns the Guild financiers into silent submission, giving undecided Landsraad lords an immediate profit motive to accept your reign.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Shaddam glares in sour disbelief at seeing ten thousand years of royal mystique dissected like a spice ledger, snapping that cold arithmetic never quenched proud noble hatred.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Your Mentat statecraft locks half the Imperium into bloodless compliance, yet Irulan notices how little room your gleaming equations leave for human grief, pride, or fanatic devotion.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e18",
        "title": "Irulan's Loveless Betrothal",
        "prose": (
            "Princess Irulan Corrino steps forward from her father's shadow, tall and luminous in gold-threaded "
            "white silk untouched by the storm's grime. Bene Gesserit poise keeps her voice steady as silk-wrapped "
            "steel while she looks squarely into your blue-within-blue eyes. Without her imperial hand, the Landsraad "
            "will call you a usurper and bleed a hundred worlds; with it, you bind your house to Wallach IX's daughter. "
            "Ten paces away, Chani watches without blinking, her hand resting bare on her crysknife."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Accept Irulan's hand strictly as a dynastic seal, declaring openly she will never share your bed or bear your heir.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan absorbs the harsh public terms without lowering her golden chin, accepting the gilded cage of Empress in name alone while Chani's guarded posture eases by a fraction.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Shaddam trembles with outraged paternal fury at hearing his eldest daughter reduced to a paper consort, while Mohiam's furious glare marks the Sisterhood's breeding plans ruined.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Your brutal honesty spares Irulan false illusions today, yet the icy flicker behind her polite curtsy foretells years of lonely resentment that conspiracy will find easy to water.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "Grant Irulan honored partnership as Imperial Chronicler and diplomat while keeping your hearth sworn faithfully to Chani.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Offering Irulan genuine intellectual dignity rather than cold humiliation catches her off guard; a flicker of real gratitude warms her composed face as she accepts the chronicle's mantle.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Chani narrows her eyes at the generous title awarded to the Emperor's daughter, reminding you quietly that a Bene Gesserit holding the official pen shapes how centuries remember truth.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Giving Irulan a worthy role tempers her immediate bitterness, yet Mohiam's faint approving nod suggests Wallach IX welcomes any court post placing their sister beside your seal.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Refuse the Corrino marriage entirely and proclaim that an Atreides conqueror needs no Princess's ring to validate victory.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Rejecting the loveless bargain fills Chani's eyes with fierce, relieved warmth while Stilgar cheers your refusal to dilute Fremen truth with Corrino court bargains.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Without Corrino legitimacy, Shaddam's advisors immediately declare that fifty Great Houses will treat your reign as outlawed tyranny, guaranteeing a far bloodier interstellar crusade.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Irulan bows with startled relief and unexpected respect, free from an unloved throne—yet free also to carry House Corrino's legal claim into exile as a rallying banner against you.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "[VOICE] Bind Irulan in a private harmonic cadence, pledging dignity for her house in exchange for absolute truth inside your court.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your resonant pitch bypasses her Sisterhood armor without crushing her pride, drawing forth an unexpectedly candid vow to protect her father's peace rather than feed Wallach IX intrigue.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Irulan catches the velvet compulsion instantly and stiffens behind her cool mask, reminding you softly that Voice can command a wife's lips without ever buying her loyalty.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "The quiet vocal compact secures a calmer throne room today, though Chani recognizes that secret Bene Gesserit frequency immediately and tightens her jaw against palace subtleties.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e19",
        "title": "History Will Call Us Wives",
        "prose": (
            "As the Corrino courtiers step back to draft the imperial proclamation, Chani turns sharply toward the "
            "dust-swept archways, shoulders squared against the sting of seeing another woman named beside you. "
            "Lady Jessica crosses the scarred stone quickly and catches Chani's wrist with the quiet understanding "
            "of a woman who once stood concubine to Duke Leto so statecraft could sleep easy. \"Think on it, Chani,\" "
            "Jessica murmurs softly. \"That princess shall have the name, yet she shall have less than a shadow. "
            "History will call us wives.\""
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Cross the floor to take Chani's hand before every noble witness and swear your heart belongs to Sietch Tabr alone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding Chani openly before the defeated court melts the ice in her dark eyes; she presses her cheek briefly to your dusty sleeve while Jessica smiles with bittersweet recognition.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Chani grips your fingers hard and whispers fiercely that she never asked for comforting speeches—only that the desert man Usul survive the gilded monster waiting on that throne.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Your public vow steadies Chani's fierce heart today, yet Irulan watches the tender gesture from the dais and privately records how deeply one desert woman holds the Emperor's vulnerability.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "Echo Jessica's hard lesson quietly, asking Chani to walk beside you through the burden neither of you chose.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sharing the plain weight of necessity rather than sweet flattery respects Chani's desert strength; she wipes ash from your brow and vows to stand beside you as long as breath holds.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Chani pulls half a pace away from Jessica's cool Bene Gesserit comfort, muttering darkly that noblewomen always call heartbreak duty when they trade love for crowns.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Your shared acceptance binds all three of you into a quiet Atreides core, though a cold prescient flash shows you how brutally the price of loving an Emperor will fall on Chani's years ahead.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Promise Chani privately that once Arrakis is secure you will step down from imperial pomp and return to the deep bled.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The hope of open sand and starlit dunes brings a rare, luminous smile back to Chani's face, reminding you both that a human life still exists beyond banners and prophecy.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Jessica lays a cool, gentle hand on your arm and murmurs that rulers always promise themselves an exit—until the empire they conquered locks every door behind them.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Chani clasps your promise like precious catchpocket water, even as your own prescient silence whispers that the only desert walk awaiting you lies twelve bitter years down a blinded track.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e20",
        "title": "Stilgar's Transformed Devotion",
        "prose": (
            "Naib Stilgar approaches the dais carrying the broken golden Lion banner of Shaddam IV, dust caked in "
            "the deep lines beside his fierce blue-on-blue eyes. Yet as he halts before you, something terrible "
            "breaks inside your chest. The proud desert chieftain who once argued with you as an equal friend now "
            "drops his gaze in reverent awe, awaiting a prophet's miracle rather than a comrade's counsel. "
            "Beside you, Chani watches the change with quiet grief: you have gained a fanatic and lost a friend."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Grip Stilgar roughly by both shoulders and command him by Sietch Tabr's water-oath never to kneel to Usul.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your blunt desert clasp jolts the old Naib straight back into Stilgar's eyes; he grins crookedly through the soot and swears to tell you plain truth whenever palace sycophants lie.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Stilgar tries earnestly to meet your eyes as an equal, yet the sheer awe of watching you humble Emperor and Guild alike makes his voice drop involuntarily into formal reverence.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Fighting to preserve Stilgar's dignity warms Chani's troubled heart, though she sees the surrounding Fedaykin interpret even your humility as further proof of divine perfection.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "Accept Stilgar's reverent bow without protest and appoint him supreme Marshal of the Fremen legions boarding orbit.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Naming Stilgar commander of the rising crusade channels Fremen devotion under the steadiest veteran hand on Arrakis, bringing grim military discipline to the ecstatic tribesmen.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Chani turns sharply away as Stilgar accepts the banner on bent knee, grieving aloud that the throne has already begun devouring the proudest men of the deep desert.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Embracing the prophet's distance turns Stilgar into an iron shield for your reign, yet the hollow ache in your ribs confirms that from this heartbeat forward, no creature will speak to you unafraid.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Task Stilgar with guarding the old desert sietches and preserving Fremen water-discipline against off-world luxury.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Entrusting him with the soul of the sietches rather than imperial pageantry restores fierce purpose to Stilgar's stance, anchoring Arrakis's true desert heritage against coming corruption.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Younger war-naibs clamor loudly that keeping Stilgar home on Arrakis wastes their fiercest commander while rebellious Great Houses still scoff at Muad'Dib across the stars.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Stilgar accepts the guardianship with quiet pride, yet Chani whispers gently that keeping the old ways pure will become the hardest war of all once ocean-world wealth floods Arrakeen.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Share the unspoken maker-hook salute of the deep erg, reminding Stilgar that Shai-Hulud humbles every rider alike.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking the raw brotherhood of riding grandfather worms pierces through imperial myth in a heartbeat; Stilgar laughs quietly and clasps your forearm as true Naib to Naib once more.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Though the desert sign eases Stilgar's tense shoulders, he warns solemnly that ten million Fremen outside these walls no longer see a sandrider—they see the Mahdi promised for centuries.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "The ancient greeting heals the widening rift between you for one bright afternoon, leaving Chani hopeful that Arrakis's dry wisdom might still tame the coming empire.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e21",
        "title": "Alia's Crimson Knife and the Sisterhood's Debt",
        "prose": (
            "Near the shattered viewport, four-year-old Alia wipes the faint poison sheen from her gom jabbar "
            "needle against a strip of torn Harkonnen velvet, smiling with the uncanny, ancient composure of "
            "ten thousand awakened Reverend Mothers. Reverend Mother Mohiam watches the child from across the room "
            "with pale, unblinking dread, while Lady Jessica lingers halfway between daughter and son—haunted by "
            "the knowledge that drinking the Water of Life while pregnant unlocked a door neither Sisterhood nor "
            "Emperor knows how to close."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Kneel to Alia's eye level and remind her gently that she is still your little sister before she is any ancestor's vessel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For a fleeting heartbeat the ancient chorus inside Alia quiets and a real four-year-old child leans briefly against your stillsuit shoulder, filling Jessica's eyes with sudden relieved tears.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Alia tilts her head with eerie adult irony and murmurs that childhood died inside the Water of Life, reminding you softly that Baron Harkonnen's blood still whispers beneath her ribs.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Anchoring Alia in family warmth shields her fragile ego today, yet Jessica's tight jaw admits silently that she can barely bear looking into the terrifying depths of her own daughter's eyes.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "Proclaim Saint Alia of the Knife as guardian of the Atreides household so neither Wallach IX nor the Qizarate dare touch her.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Surrounding Alia with sacred Atreides authority forces Mohiam to lower her gaze completely, guaranteeing that no Bene Gesserit executioner will ever approach your sister unchecked.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Jessica whispers urgently that turning a pre-born child into a living icon of the Fremen priesthood will drown her tender selfhood beneath ten million screaming worshippers.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Alia accepts the awesome title with a gleaming, sharp-edged curtsy that chills the room—already tasting how effortlessly religious terror bends adult knees before her.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Ask Jessica to stay beside Alia on Arrakis rather than returning to Caladan, sharing Bene Gesserit safeguards together.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Jessica hesitates before nodding gravely, recognizing that abandoning an awakened child to desert fanatics and ancestral ghosts would be a betrayal no penance on Caladan could ever wash clean.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Alia flashes a bitter, precocious frown, telling her mother bluntly that she needs no frightened teacher who still flinches whenever her daughter speaks in the old voices.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Keeping Jessica near creates a sturdy protective circle around Alia's mind, yet it also tethers Wallach IX's proudest renegade directly inside the heart of your new imperial court.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach silently across ancestral resonance with Alia to erect an inner bulwark shutting out the dead Baron's laugh.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your mind meets Alia's across the swirling genetic ocean, forging a silent treaty of disciplined inner walls that pushes the greedy Harkonnen shadow back into the dark for years to come.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Entering Alia's roaring ancestral chorus nearly drags your own identity under; you break contact gasping as Baron Vladimir's phantom chuckle echoes wickedly behind your own ears.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "The shared mental discipline grants Alia precious breathing room against Abomination, while Jessica watches brother and sister communicate without a syllable and trembles at what her disobedience birthed.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e22",
        "title": "The Highliners Above the Dust",
        "prose": (
            "Through the cracked transparisteel cupola above Arrakeen, orange storm-light fades into cold desert "
            "twilight where silver specks of Guild Heighliners hang suspended across the zenith. Down on the blasted "
            "plain, tens of thousands of Fremen raise the green-and-black Atreides hawk beside captured Imperial "
            "banners, chanting \"Muad'Dib!\" in a rising surf that vibrates through your boots. You feel the Jihad "
            "like a flood behind a hairline crack—already too vast for one man's hands, waiting only for the first "
            "shuttle to lift."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order Guild transports to hold orbit and forbid any Fremen legion from embarking off Arrakis until diplomatic terms settle.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Locking down orbital embarkation buys precious months to parley with shaken Great Houses, halting the first frantic wave of religious slaughter before zealots taste off-world skies.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Stilgar warns grimly that rebellious fiefs are already mobilizing atomics and mercenary fleets in the outer sectors, insisting hesitation will force your tribesmen to fight twice as hard later.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "The Guild envoys swiftly transmit your embarkation freeze with visible relief, yet their covert glance shows they hope delay will let Landsraad coalitions regroup against Arrakis.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "Release the green-and-black standard to the waiting Heighliners and direct the Fedaykin squarely toward defiant Great Houses.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Steering the unavoidable storm toward armed military citadels rather than helpless civilian worlds gives the Jihad a terrifying focus, launching your unstoppable banner into the stars.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "A tidal roar rolls up from the plain as Fremen squads race toward landing craft; you already taste the ash of sixty-one billion lives burning across the next twelve years.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Guild steersmen bend instantly to ferry your legions into the dark, knowing every world your fanatics conquer binds interstellar spaceflight even tighter to Muad'Dib's spice monopoly.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Impose an iron Atreides code of war forbidding orbital bombardment or sterilization of any planet that lowers its banners.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Binding your Fedaykin marshals under personal blood-oath to spare surrendering cities carves a narrow dike of mercy into the coming flood, preserving millions who would otherwise turn to glass.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Fanatic young priests of the newborn Qizarate murmur privately behind Stilgar's back that infidel worlds deserve no soft Atreides treaties once the Mahdi's banner rises.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Your merciful edicts earn awed respect from Guild observers, yet Stilgar reminds you sorrowfully that once legions cross fold-space, orders written on Arrakis arrive weeks after blades fall.",
                        "next": "b1_a12_e23",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the three dozen rebellious star-systems likely to ignite first and quarantine their trade lanes before firing a shot.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Pinching off melange and fold-space credit to thirty-six flashpoint worlds breaks half the looming rebellion through ledger pressure alone, starving would-be crusaders of ships before blood spills.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "The Guild representatives flinch at the surgical ferocity of your economic blockade, warning that cornered Great Houses cut off from spice turn desperate enough to gamble with hidden atomics.",
                        "next": "b1_a12_e23",
                    },
                    {
                        "text": "Your cool Mentat containment spares entire sectors from Fremen torching today, yet Stilgar sees the wild restless hunger in his warriors' eyes—a pressure still demanding an outlet across the stars.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b1_a12_e23",
        "title": "The Silent Heartbeat Before the Storm",
        "prose": (
            "\"Every myth begins in one breathless pause where the victor looks down at his bloodied hands and decides "
            "which legend he dares unleash upon the stars.\" —from Muad'Dib: The Ninety-Nine Wonders of the Universe "
            "by the Princess Irulan. The shattered audience hall falls hushed around you. Shaddam's signet cools upon "
            "the charter, Feyd-Rautha's blood darkens the tiles, Mohiam stands mute, and Guild steersmen await your "
            "final signal. With Chani at your elbow, Jessica steady behind you, and Irulan's stylus poised, you draw "
            "one last desert breath before stepping onto the precipice of the Lion Throne."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Bind Voice, Weirding, and desert law into one iron will and step forward to claim the Golden Lion Throne.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your measured footsteps mount the Imperial dais with undeniable sovereignty; banners dip across the shattered hall as House Atreides ascends into legend and the twelve-year storm gathers overhead.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Even as courtiers sink to their knees before your calm authority, the sheer weight of ten thousand worlds settles onto your shoulders like hot basalt pressing every soft memory flat.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Irulan dips her stylus to record the birth of a new Imperium, yet Chani's quiet squeeze on your wrist asks whether any throne is worth the fierce innocence you leave behind on these steps.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Hold fast to Atreides restraint and water-discipline, vowing to rule by austere law rather than unbridled worship.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Standing sober and still in dusty stillsuit cloth rather than Corrino gold anchors the room in quiet dignity, signaling that Duke Leto's honor has survived the fire of Arrakis.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Though your calm pledge steadies Irulan and the shaken Guild witnesses, the rising thunder of chanting Fedaykin outside warns that restraint will be tested on every world you claim.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Chani nods with fierce, dry-eyed pride beside you, recognizing that whatever history calls your reign, the man stepping onto this precipice still remembers the weight of a single drop of water.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "Turn one last glance toward the open southern erg and weigh whether walking away could still break prophecy's lock.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Remembering Count Fenring's unpredicted refusal keeps one sliver of human freedom alive inside your pulse as you turn back toward the waiting court and choose your final horizon.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Outside the broken doors the desert wind howls through the breached Shield Wall, reminding you that too many blood-oaths have already been sworn for easy retreat into anonymity.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Irulan notices your brief longing glance toward the empty dunes and realizes with sudden, startling sympathy that the conqueror of the universe feels more imprisoned than the Emperor he just unseated.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Open the full spice-trance nexus across every converging thread so your final step chooses from complete sight.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "Time spreads before you like crystal dunes under twin moons—Jihad, restraint, sietch sovereignty, and hidden narrow tracks glowing sharp and distinct as you step cleanly onto the precipice.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "The terrible clarity burns behind your blue-on-blue eyes like desert noon, revealing both the dazzling crowns within reach and the three-thousand-year shadow waiting far beyond your lifetime.",
                        "next": "b1_a12_e24",
                    },
                    {
                        "text": "Seeing every branch laid bare brings an eerie, quiet peace to your breath—even as you recognize that one unseen corner beside Fenring and Siona's distant future will forever elude your gaze.",
                        "next": "b1_a12_e24",
                    },
                ],
            },
        ],
    },
]

