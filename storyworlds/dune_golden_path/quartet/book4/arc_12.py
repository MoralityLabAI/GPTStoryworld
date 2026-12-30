"""Book IV (God Emperor of Dune) · Arc 12: The Wet Gravel Bank, Final Exchange with Siona & Duncan, Exodus of the Sandtrout, and Grand Judgment of the Golden Path.

23 bespoke SweepWeave 0.1.9 encounters (b4_a12_e01 .. b4_a12_e23).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a12_e01",
        "title": "The Gravel Bank Below the Gorge",
        "prose": (
            "\"Every god who dies by water learns at last whether his flesh was clay or covenant.\" "
            "—from The Stolen Journals, Dar-es-Balat Cache. You haul seven meters of blistered, smoking "
            "pre-worm bulk up from the boiling Idaho River onto wet gray gravel. Each drop of rain "
            "hisses like molten lead against loosening sandtrout armor, throwing bitter blue-violet spice "
            "vapor across the canyon floor. High overhead, severed bridge cables whip through wet wind "
            "while Siona Atreides and Duncan Idaho scramble down slick shale toward your steaming flank."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Drag your burning segments higher onto dry basalt pebbles and anchor your human face toward Siona.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With grinding strength you clear the scalding waterline, settling across dry river stones so your cooling cowl faces Siona squarely as the final lesson of your reign begins.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "Sizzling fissures tear open along your lower ridges as gravel scrapes away cooked membrane, forcing an involuntary hiss that sends Duncan sliding into a defensive sword crouch.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "Moving clear of the shallows buys precious minutes of lucidity, yet Siona notices how deliberately you orient your dying torso toward the walled Sareer rather than her blade.",
                        "next": "b4_a12_e11",
                    },
                ],
            },
            {
                "text": "Let the cold river lap your trailing tail while conserving breath to speak before the smoke blinds you.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Surrendering your burned lower segments to the current stills the agony long enough to gather clear human speech, startling Duncan with the quiet dignity left inside your voice.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "Boiling white froth climbs higher up your flanks in choking cinnamon clouds, driving Siona back three paces while she curses your stubborn refusal to die neatly on command.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Staying half-submerged looks like defeated exhaustion to the approaching rebels, yet the sudden chill already signals deeper dermal layers to uncouple and begin their secret escape.",
                        "next": "b4_a12_e09",
                    },
                ],
            },
            {
                "text": "Turn your broad flipper-hand toward the shattered canyon boulders and study Siona's approach without summoning a guard.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving the gorge floor free of Fish Speaker horns lets Siona walk right up to your bruised cowl, proving that the Tyrant himself welcomes an unpredicted executioner.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Duncan snarls that your stillness smells like another subtle trap, holding Siona's elbow back until he confirms no hidden Ixian weapon lurks beneath your smoking folds.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "Watching Siona step across wet stones unseen by any inward vision fills your ruined chest with a sharp, private triumph that neither rebel can quite decipher yet.",
                        "next": "b4_a12_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Contract your surviving desert rings into an ancient maker-coil to shield your dry inner spice-core from rain.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three thousand years of desert discipline curl your charred segments inward like an elder Shai-Hulud weathering a storm, preserving enough dry interior breath to command the bank.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "The sudden monstrous heave rattles loose shale down the gorge walls, reminding Duncan with visceral terror how effortlessly even a dying sandworm could crush every witness present.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Sealing the inner spice-core extends your final hour on wet gravel, yet Siona sees the ancient Fremen instinct in your posture and realizes how fiercely you still guard desert law.",
                        "next": "b4_a12_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e02",
        "title": "Ashes of the Royal Cart",
        "prose": (
            "Fifty paces upstream, twisted plasteel ribs of the royal cart protrude from churning gray rapids. "
            "No breath rises from the crushed canopy where Hwi Noree's small hands rested minutes ago, and "
            "the cold gorge carries only the echo of Moneo's final cry of Siaynoq before the canyon floor "
            "swallowed him. Rain patters into your open blue-on-blue eyes, stinging like desert salt as the "
            "boy inside four tons of scalded sandtrout confronts the terrible quiet left behind by the two "
            "mortals who loved him without fear."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Speak Hwi Noree's name aloud into the falling rain and honor Moneo's lifetime of silent service.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Grief breaks cleanly through imperial armor as you name both gentle souls to the river wind, softening Duncan's glare into a sudden, devastated stillness beside the wreckage.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "Siona tightens her jaw against your mourning, snapping that her father Moneo died enslaved to your myth while an Ixian decoy bought your affection far too late.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Whispering Hwi's name steadies the solitary human voice inside your mind, yet the tremor in your throat exposes how dangerously close tenderness came to derailing three millennia.",
                        "next": "b4_a12_e12",
                    },
                ],
            },
            {
                "text": "Force your gaze away from the crumpled cart and accept their deaths as the price of humanity's escape.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hardening your grief into cold necessity returns the Tyrant's iron composure to your scarred brow, preparing your waning breath for the harsh political transfer now upon you.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Your stony indifference toward the broken carriage drives a furious oath from Duncan, who swears that no grand cosmic plan can wash Hwi's blood from your scales.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Refusing to weep looks like monstrous calculation from the shoreline, yet deep inside your ribbed throat a single unbidden dry sob recalls how Moneo's hand never shook.",
                        "next": "b4_a12_e10",
                    },
                ],
            },
            {
                "text": "Weep water openly for Moneo and Hwi in the old Fremen rite, letting wet salt burn your cheeks.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Giving moisture to the dead upon a raining planet revives an older, purer Arrakis; even angry Siona pauses in startled reverence at tears that literally sear your skin.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Each warm tear cuts a tiny smoking furrow down your ancient cheek, prompting shocked Fish Speakers peering from the ridge to shriek that their God is melting from sorrow.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "Honoring Fremen grief moves Duncan's fingers off his hilt for one heartbeat, though Siona suspects the dying Emperor is already staging his own martyrdom for future historians.",
                        "next": "b4_a12_e11",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor Hwi's cadence and Moneo's steadiness inside the ancestral chorus before your mortal ego dissolves.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though neither soul lives by blood within your inner council, your living memory seals their courage beside Chani and Paul so the coming dream will never lose human warmth.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "Ancient imperial ghosts clamor inside your skull against honoring an Ixian construct, forcing a fierce inward clash that sends blue electrical ripples leaping across your smoking hood.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Preserving Hwi's gentle voice within your fading consciousness grants you calm clarity, yet also leaves a quiet ache that will linger inside ten thousand dreaming sandtrout for ages.",
                        "next": "b4_a12_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e03",
        "title": "Nayla's Smoking Lasgun",
        "prose": (
            "Through drifting curtains of ozone and blue steam, Nayla stumbles down the wet gorge scree clutching "
            "the overheated barrel of her lasgun. Rain spatters against the blistering metal that sheared the "
            "high suspension cables on Siona's signal. The fanatical Fish Speaker drops to her knees in muddy "
            "gravel, wide eyes darting from your boiling hide to Siona's grim face—split right down the spine "
            "between ecstatic obedience to your secret command and sheer horror at having slain her own God."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Absolve Nayla quietly for keeping her impossible oath, releasing her from Fish Speaker fanaticism at last.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your gentle pardon shatters the crushing guilt choking Nayla's chest, letting her lay the scorched weapon aside while Siona grasps that even this ambush ran through your hands.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Duncan recoils in bitter fury as Nayla sobs in gratitude, cursing a tyrant who twisted human devotion so deeply that his own assassin still begs for his blessing.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Absolving Nayla calms the shoreline for a breath, yet Siona notices the unnerving gleam returning to the fanatic's eyes—an obedience ready to crown a new living idol immediately.",
                        "next": "b4_a12_e13",
                    },
                ],
            },
            {
                "text": "Tell Siona bluntly that blind obedience like Nayla's is the exact poison humanity must outgrow.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stark indictment strips every last illusion from the kneeling zealot, forging a cold flash of understanding between you and Siona about why worship always breeds slaughter.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Nayla shrieks in wounded confusion and reaches again for her hot barrel, forcing Duncan to kick the lasgun spinning across the pebbles before her panic claims another life.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "Condemning Nayla's devotion aligns with Siona's hatred of priests, yet Duncan sharply points out that your three-millennia Peace deliberately bred this exact reflex across a million garrisons.",
                        "next": "b4_a12_e11",
                    },
                ],
            },
            {
                "text": "Ignore the kneeling assassin and let Siona decide whether to spare, banish, or silence her accomplice.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Handing immediate judgment to Siona marks the genuine end of your judicial throne; she orders Nayla disarmed and sent back up the ridge as a sober warning.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "Left without your guiding command, Nayla collapses into hysterical Siaynoq chants that rattle down the canyon walls and draw armed Fish Speaker squads scrambling closer to the rim.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Siona accepts the burden of judging her zealot partner with dry eyes, yet realizes too late that sparing or executing Nayla will equally seed dangerous myths among the legions.",
                        "next": "b4_a12_e12",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch one final commanding chord through Nayla's nervous system to break her conditioning and disarm her.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A single low chord resonant with three thousand years of Bene Gesserit harmonics unspools Nayla's manic trance, dropping her weapon harmlessly into mud as lucid tears finally replace zealotry.",
                        "next": "b4_a12_e11",
                    },
                    {
                        "text": "Even weakened by river fire, your Voice strikes like thunder against the canyon walls; Duncan staggers half a step and snarls at you never to speak to him that way.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "Breaking Nayla's trance saves everyone on the gravel spit from a stray lasgun beam, yet Siona shivers at how easily one dying breath of Voice still bends human spines.",
                        "next": "b4_a12_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e04",
        "title": "The Swordmaster's Trembling Blade",
        "prose": (
            "Duncan Idaho halts six paces from your steaming cowl, rainwater dripping from his dark curls onto "
            "a naked crysknife-steel blade. Across hundreds of ghola lifetimes he has died by your hand and "
            "for your house, yet never before has he stood over a wounded God whose eyes hold the raw ache "
            "of a young boy weeping for Hwi Noree. His knuckles whiten on the grip as rage over the crushed "
            "cart collides with an ancient Atreides loyalty he cannot quite kill."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Bare the soft human throat beneath your cowl and invite Duncan to strike if vengeance will heal him.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing to flinch breaks the fever in Duncan's sword-arm; he lowers the steel inches from your blistered chin, seeing Paul's grandson beneath the worm at last.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Duncan drives his blade angrily into the wet gravel beside your cheek instead, accusing you of trying to turn even his clean hatred into a dramatic Atreides guilt-trap.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "Exposing your throat disarms his immediate strike, yet Duncan realizes with cold clarity that steel cannot kill what the river is already dispersing across the canyon floor.",
                        "next": "b4_a12_e14",
                    },
                ],
            },
            {
                "text": "Remind Duncan of Hwi's last gentleness and ask him not to drown her memory in needless hatred.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking the woman you both loved cuts straight past centuries of ghola bitterness; Duncan's breathing steadies as shared mourning replaces the blind urge to hack at dying flesh.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "Mentioning Hwi ignites a fresh blaze in Duncan's eyes as he blames your arrogant Royal Road procession for dragging the kindest soul in the universe onto a rigged bridge.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Duncan sheathes half his rage in Hwi's honor, yet Siona watches his softened face uneasily, wondering whether the ghola still carries too much of old Caladan's feudal devotion.",
                        "next": "b4_a12_e12",
                    },
                ],
            },
            {
                "text": "Challenge the swordmaster to look beyond personal rage at the chaotic universe about to fall onto his shoulders.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cool Mentat framing snaps Duncan back into tactical commander's focus; he lifts his chin toward the canyon rim where rival Fish Speaker captains are already shouting conflicting orders.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Duncan scoffs that you sound like every tyrant begging his executioner to tidy up the ruins, insisting he wants no crown, no army, and no part of your schemes.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Forcing Duncan to count the coming upheavals sharpens his vigilance, yet plants a quiet dread that surviving you may prove far harder than plotting your fall ever was.",
                        "next": "b4_a12_e13",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read every micro-tremor in Duncan's prana-bindu stance and match his breathing until the killing tension snaps.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even trapped inside a dissolving sandworm, your subtle prana-bindu cadence synchronizes with Duncan's trained pulse until his weapon drops cleanly to his side in startled, wordless recognition.",
                        "next": "b4_a12_e12",
                    },
                    {
                        "text": "Feeling you mirror his combat stance reminds Duncan of every past ghola crushed in your halls; he steps sharply back, swearing no Bene Gesserit trick will ever tame him.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Calming the swordmaster's muscles earns you the precious stillness to speak your final counsels, though Siona notes with sharp alarm how instantaneously Duncan still responds to Atreides discipline.",
                        "next": "b4_a12_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e05",
        "title": "Shadow Beyond the Oracle",
        "prose": (
            "\"To look upon a human face and see nothing of tomorrow behind her eyes—that was the sole miracle "
            "the God Emperor ever prayed to behold.\" —from Oral History of the Scattering. Siona walks forward "
            "through swirling blue spice-smoke until her damp boots grind gravel inches from your hood. Everywhere "
            "else, dying flashes of prescience still map crumbling empires and burning ports, yet around her "
            "lean shoulders stretches an exhilarating, unbroken void—a living shield no oracle will ever pierce."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Smile through cracking blue vapor and praise the darkness surrounding Siona as your reign's single triumph.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Genuine joy softens your ruined features as you bless her invisibility; Siona stiffens in uneasy awe, realizing her rebellion fulfilled the one outcome you secretly worked centuries to harvest.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "Siona spits onto the steaming gravel and rejects your praise, furious that even in death you dare claim credit for the bloodline you bred like desert cattle.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Celebrating her blind spot frees Siona from fearing any hidden prescient curse, yet Duncan senses an eerie melancholy behind your smile—the relief of a watchman finally dismissed.",
                        "next": "b4_a12_e15",
                    },
                ],
            },
            {
                "text": "Warn Siona that her hidden bloodline alone is not enough unless her descendants scatter beyond every single center.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your urgent warning locks Siona's sharp mind onto the true scale of Kralizec; she nods once, swearing that no new throne on Rakis will ever bottle humanity again.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Siona narrows her eyes and asks why a tyrant who locked a million worlds in stasis now lectures rebels about scattering, accusing you of shifting faces in defeat.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "Naming the coming exodus gives Duncan a sudden, chilling grasp of your entire three-millennia cage: you compressed mankind like a bowstring solely to hurl them past reach.",
                        "next": "b4_a12_e13",
                    },
                ],
            },
            {
                "text": "Close your blue-on-blue eyes and listen solely to Siona's mortal voice without reaching for oracle sight.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shutting away the terrible kaleidoscope of futures restores simple human presence to the gravel bank, drawing Siona to crouch closer so her whispered anger reaches you unadorned.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "Misreading your closed lids as contemptuous withdrawal, Siona grabs a loose stone in exasperation and demands you look at the flesh-and-blood Atreides who finally broke your Peace.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "Resting in pure blindness recalls Paul Muad'Dib's final desert walk, yet lets Siona speak an unguarded vow that even your deepest ancestral memories could never have foreseen.",
                        "next": "b4_a12_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the shimmering border where your oracle web stops dead against Siona's silhouette to confirm the shield holds.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every luminous thread of future sight shatters cleanly into silent silver mist around Siona's ribs, sealing absolute mathematical proof that no hunter-seeker oracle can ever track her children.",
                        "next": "b4_a12_e13",
                    },
                    {
                        "text": "The intense prescient recoil sears behind your temples like hot sand, making your hood convulse while Siona steps back defensively against the sudden glare of your blue eyes.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "Confirming the impenetrable void fills your dying mind with serene certainty, even as one dark periphery warns that Ixian machines will soon imitate what Siona carries in living blood.",
                        "next": "b4_a12_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e06",
        "title": "Blue Vapor and the First Detachment",
        "prose": (
            "A sharp wet pop echoes along your ribs as dozens of leathery, palm-sized sandtrout peel free "
            "from the steaming belly-plates. Exposed to river mist, the ancient dermal symbionts bristle with "
            "violet sparks before flopping heavily across slick gravel toward the dry canyon talus. Thick "
            "cinnamon-sharp smoke erupts from the raw cavities they leave behind, revealing charred pale bone "
            "and pulsing spice-essence where your colossal imperial form begins to unravel into living desert seed."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Release the neural tether willingly so the first wave of sandtrout escapes undamaged toward dry canyon sand.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Loosening your ancient symbiotic grip lets hundreds of sleek brown vectors slither swiftly past the wet bank toward the Sareer, carrying the first silent promise of returning dunes.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Each uncoupled plate leaves stinging cold rain pouring straight into open tissue, wringing a metallic groan from your throat that sends horrified Fish Speakers scattering along the cliff.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "Siona watches the darting vectors vanish into dry shale and suddenly realizes why the green gardens of Rakis were never meant to survive your final afternoon.",
                        "next": "b4_a12_e16",
                    },
                ],
            },
            {
                "text": "Clench your remaining hide tight to slow the dissolution until every final testament has been delivered.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Iron muscular willpower seals the upper torso against immediate collapse, holding your human mind clear and commanding while blue smoke curls lazily around your shrinking shoulders.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "Trapped sandtrout writhe violently beneath your stubborn skin like captive eels, blistering your throat with acrid spice-heat until even Duncan recoils from the suffocating cinnamon cloud.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "Delaying the breakup buys lucid minutes for statecraft, yet risks scalding dozens of escaping vectors in rising river mist before they can carry the desert cycle home.",
                        "next": "b4_a12_e14",
                    },
                ],
            },
            {
                "text": "Point out the escaping vectors to Siona so she understands the worms will return without human masters.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona kneels to watch a glistening sandtrout seal a raindrop beneath its leathery folds, grasping with sudden wonder how ecology itself will undo your imperial greenery.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "She bristles at the thought of green rivers drying back into lethal sand, warning you that billions across Rakis will curse the desert's return during the lean decades ahead.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Even as Siona absorbs the ecological revelation, she catches a strange flicker of awareness inside the fleeing creatures' motion—an unsettling hint that you are not truly leaving.",
                        "next": "b4_a12_e15",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Imprint old Fremen water-sealing rhythms into the departing sandtrout so they seek the deep aquifers first.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Instinctive desert cadence pulses down your nerve cords; the fleeing swarm turns in disciplined arcs straight toward the porous limestone channels feeding the Sareer's hidden bedrock.",
                        "next": "b4_a12_e14",
                    },
                    {
                        "text": "Channeling so fierce a desert command drains heat rapidly from your chest, turning your speech to dry rustling grit that forces Siona to lean down to hear.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "Directing the sandtrout toward the deep aquifers guarantees Shai-Hulud's resurrection within centuries, yet seals the swift doom of every green orchard Moneo once loved outside Onn.",
                        "next": "b4_a12_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e07",
        "title": "Broken Ranks on the Gorge Rim",
        "prose": (
            "Above the fractured bridge abutments, two companies of elite Fish Speakers spill out of armored "
            "transports onto the rain-slick road. Trained for generations to worship your unbreakable Peace, "
            "their iron formation cracks at the sight of seven meters of burning blue vapor collapsed on "
            "river gravel. Half the warriors raise lasguns toward Siona and Duncan while others tear off "
            "their helmets, wailing broken hymns of Siaynoq into the gray sky as discipline dissolves into panic."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order the Fish Speaker captains to hold fire and spare the bank, preventing a pointless slaughter in the gorge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear command climbs the echoing canyon rock and freezes forty raised barrels at once, preserving Siona and Duncan while proving Moneo's disciplined officers still know restraint.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "A zealous lieutenant shrieks that rebels must be using an acoustic fake and fires a warning shot into the river foam, showering everyone on the bank with scalding spray.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "Halting the volley buys quiet on the gravel bank, yet Duncan spots two captains whispering furiously over encrypted wrist-coms, already calculating which provincial commander will seize Onn first.",
                        "next": "b4_a12_e09",
                    },
                ],
            },
            {
                "text": "Keep silent and let the Fish Speakers confront the terrifying vacuum of an emperorless sky on their own.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your deliberate refusal to rescue their certainty forces the veteran sergeants to think for themselves; after a breathless pause, they lower weapons and ring the rim defensively.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "Without your voice to anchor them, fistfights and frantic curses erupt between fanatical acolytes and pragmatic officers along the parapet, spilling clattering gear over the cliff edge.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "Letting the legions taste orphanhood immediately mirrors the larger fracture racing across the stars, though Siona grimaces at how dangerously close their panic came to turning the gorge to ash.",
                        "next": "b4_a12_e15",
                    },
                ],
            },
            {
                "text": "Signal Duncan to step into clear view beneath the rim and claim temporary command of the stunned guard.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recognizing the legendary Commander of the Royal Guard standing unharmed beside Siona steadies the shaken platoons instantly, turning wild grief into grim, orderly perimeter watch.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "Several veterans roar that the ghola stands beside the assassins and refuse his gesture, forcing Duncan to bark clipped parade-ground threats until older officers drag the dissenters back.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "Stepping forward saves the shoreline from crossfire, yet Duncan glares back down at your steaming face—furious that you maneuvered him into wearing imperial command once again.",
                        "next": "b4_a12_e16",
                    },
                ],
            },
            {
                "text": "[VOICE] Project a resonant imperial halt across the canyon acoustics so every weapon locks downward in reverent silence.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Tuned precisely to the wet basalt canyon walls, your Voice rolls upward like desert thunder; two hundred Fish Speakers drop smoothly to one knee with safeties clicked shut.",
                        "next": "b4_a12_e15",
                    },
                    {
                        "text": "The sheer acoustic strain ruptures scorched vessels across your hood, leaving blue-streaked froth along your lips while stunned officers stare down in terrified worship.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "Commanding absolute silence spares every life below the shattered bridge, yet confirms Siona's darkest fear: half those kneeling soldiers will spend decades hunting a new tyrant to obey.",
                        "next": "b4_a12_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e08",
        "title": "Static From a Million Worlds",
        "prose": (
            "A shattered Fish Speaker field relay lies half-buried in wet silt beside the wrecked cart, its "
            "damaged crystal speaker spitting crackling dispatches from Onn, Citadel Command, and orbiting "
            "Spacing Guild couriers. Even before your heart stops, rumors of the collapsed Idaho Bridge are "
            "leaping across heighliner relays. Provincial governors demand spice quotas, Ixian envoys seal "
            "their embassies, and Bene Gesserit watchers begin moving quietly through the dusk of a fracturing empire."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_siona",
        "options": [
            {
                "text": "Broadcast one final laconic line into the open relay confirming the Tyrant is dead and the cage is open.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your dry, unmistakable voice crackles out toward a million worlds without blessing or successor, snapping three thousand years of enforced stillness cleanly in two across the stars.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "Over the sputtering channel, panicked Citadel adjutants scream denials and threaten orbital reprisals, proving how violently entrenched bureaucrats cling to a corpse's authority.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "Announcing your own death prevents rival Guild and Tleilaxu cabals from hiding the truth, yet Siona realizes the sudden shockwave will ignite the Famine Times overnight.",
                        "next": "b4_a12_e10",
                    },
                ],
            },
            {
                "text": "Crush the sputtering relay beneath your blistered flipper so history unfolds without one more imperial decree.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Plasteel snaps cleanly into muddy gravel, restoring the sound of rain and river water as you refuse to script one single word of the coming free centuries.",
                        "next": "b4_a12_e09",
                    },
                    {
                        "text": "Duncan protests that silencing the relay hands Guild spies and Citadel priests hours of unchecked rumor to twist your death into fresh purges across Rakis.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "Smashing the box honors Siona's fierce craving for an unguided dawn, yet leaves the fractured Fish Speaker high command scrambling blind through conflicting whispers.",
                        "next": "b4_a12_e16",
                    },
                ],
            },
            {
                "text": "Listen closely to the Guild and Ixian frequency spikes and decode their opening moves for Siona.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tracking the burst-code rhythms exposes Ixian shuttle launches and Guild reserve locks at once, arming Siona with razor-sharp intelligence before she even climbs out of the gorge.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "The rapid stream of mercenary betrayals sickens Duncan, who mutters that every great house and guild waited like jackals for the scent of your spilled blood.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "Handing Siona the enemy telemetry steadies her political footing, yet quietly warns her that the Ixian no-ship builders are already moving faster than any rebel council.",
                        "next": "b4_a12_e09",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map the cascading collapse of spice logistics across the relay traffic and hand Siona three choke-point warnings.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your lightning Mentat synthesis isolates the three starports, two Bene Gesserit couriers, and one Tleilaxu fleet poised to strike—giving Siona a clean playbook to outmaneuver them all.",
                        "next": "b4_a12_e16",
                    },
                    {
                        "text": "Siona absorbs your ruthless calculus with grim respect, yet pushes back sharply when your numbers show whole agricultural worlds starving once Guild spice-rationing shatters.",
                        "next": "b4_a12_e10",
                    },
                    {
                        "text": "Even while dying on river pebbles, your cold statecraft still towers over every faction in orbit, leaving Duncan unnerved by how effortlessly you foresee their greed.",
                        "next": "b4_a12_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e09",
        "title": "The Rebel's Inheritance",
        "prose": (
            "\"Do not fear the hatred of your children; fear only that they grow too comfortable inside the walls "
            "you built.\" —from Collected Sayings of Leto II. Now only rain and blue mist stand between your "
            "shrinking human face and Siona Atreides. She kneels on cold gravel, staring straight into your "
            "blue-on-blue eyes without flinching. Three thousand five hundred years of selective breeding, "
            "hated stasis, and desert terror come down to this fierce, unpredicted daughter who demands to know "
            "what your Golden Path finally leaves in her hands."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Tell Siona plainly that she holds the gift of human unpredictability and must never surrender it to any church.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stark clarity cuts away three millennia of royal riddle; Siona grips her damp cloak and vows that neither Bene Gesserit mothers nor Fish Speaker priests will harness her blood.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Siona answers fiercely that she never asked to carry a whole species on her spine, accusing you of trading one invisible chain for another on your deathbed.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Naming her inheritance settles a quiet awe over Siona's fury, though Duncan notices she still refuses to promise whether her children will forgive the monster who shaped them.",
                        "next": "b4_a12_e19",
                    },
                ],
            },
            {
                "text": "Urge Siona to remember the Sareer night when she saw Kralizec, and guard humanity against extinction above all.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Memory of those relentless autonomous hunter-seekers flashes across Siona's dark eyes; her jaw locks in solemn agreement as she acknowledges why the Golden Path had to wound.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "She shakes her head sharply, insisting that terror of distant extinction can justify any atrocity and swearing she will fight future machines without becoming a second God Emperor.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Invoking her desert vision bridges the canyon between tyrant and rebel for one breathless instant, yet leaves Siona haunted by how closely her own stubbornness mirrors yours.",
                        "next": "b4_a12_e17",
                    },
                ],
            },
            {
                "text": "Give Siona no orders at all—only your quiet confession that an Atreides must choose her own horizon.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Refusing to issue a final command disarms Siona more completely than any argument; she bows her head once in genuine desert respect to an ancestor who finally lets go.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Siona lets out a brittle laugh through the drizzle, remarking that after thirty-five centuries of micromanaging human history, your sudden humility arrives conveniently at your last breath.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Leaving her horizon wholly unwritten honors the deepest root of the Siona shield, yet forces Duncan to step closer beside her against the terrifying openness ahead.",
                        "next": "b4_a12_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Describe the exact vanishing edge where every future she chooses turns opaque, proving her freedom is real.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Hearing you trace the ragged cliff where oracle light breaks cleanly around her name brings stunned tears to Siona's lashes—proof at last that her will belongs to no god.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Even describing the blind spot taxes your failing nerves, drawing a thin line of blue smoke from your nostrils while Siona snaps at you to stop peering into time.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Witnessing your ecstatic relief at your own blindness shifts Siona's hatred into something far stranger and heavier: the sudden burden of being the first truly free Atreides.",
                        "next": "b4_a12_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e10",
        "title": "Elegy With the Eternal Ghola",
        "prose": (
            "Duncan Idaho kneels beside Siona on the damp pebbles, rainwater coursing down scars earned across "
            "a wall climb that nearly broke his fingers. For three thousand five hundred years you summoned his "
            "flesh back from Tleilaxu tanks again and again—friend, critic, conscience, and anchor to the old "
            "human standard. Now the last Duncan of your reign looks into your failing eyes and asks, quiet as "
            "a grave-keeper, whether any piece of the boy from Sietch Tabr ever truly survived inside the Worm."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Confess that you kept calling Duncan back because only his old-world decency kept your humanity alive.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unadorned honesty strikes straight through decades of ghola resentment; Duncan's shoulders drop as he murmurs an old Caladan farewell meant for Duke Leto's grandson alone.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Duncan shakes his head bitterly, telling you that friendship bought from Tleilaxu flesh-vats and ended whenever you grew bored was always a tyrant's loneliest vanity.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Acknowledging his role as your moral compass softens Duncan's anger, yet plants a quiet ache when he remembers how many earlier Duncans died without ever hearing those words.",
                        "next": "b4_a12_e20",
                    },
                ],
            },
            {
                "text": "Entrust Siona's temper to Duncan's steadiness, asking him to stand beside her without letting a new empire harden.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan glances at Siona's fierce profile and gives one slow, solemn nod, swearing his blade and old-world memory to keep her rebellion clean of fresh despotism.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Both Siona and Duncan bristle at your matchmaking on wet gravel, reminding you sharply that neither of them is a chess piece left on your Citadel board.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Charging Duncan with guarding Siona's conscience binds the last swordmaster of Caladan to the first free Atreides—quietly echoing the very coupling your genetic ledgers once hoped for.",
                        "next": "b4_a12_e18",
                    },
                ],
            },
            {
                "text": "Tell Duncan the boy from Sietch Tabr died the day he donned sandtrout skin—except in the hour Hwi loved him.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "That brutal tenderness brings a sudden glaze of tears to Duncan's eyes; he rests one calloused palm gently against your cool forehead as if forgiving an impossible brother.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Duncan flinches away from your grief over Hwi, whispering that two men who loved the same woman should never have dragged her into a canyon built for regicide.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Admitting how brief your mortal return truly was dignifies Hwi's short life, yet leaves Siona uneasy at the sudden tragic sympathy uniting ghola and God Emperor.",
                        "next": "b4_a12_e19",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak to Duncan in Paul Muad'Dib's exact boyhood voice from Castle Caladan to honor his first oath.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The vanished timber of nine-year-old Paul greeting his swordmaster by the sea-cliffs brings Duncan to stunned silence; he presses two fingers to his brow in the oldest Atreides salute.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Hearing his dead young lord's cadence pour from a steaming worm's throat makes Duncan stagger backward, begging you to keep the ghosts of Caladan out of this bloody gorge.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Letting Paul say goodbye through your dying lungs heals three thousand years of exile in Duncan's chest, though Siona watches warily as ancient ghosts reach across the rain.",
                        "next": "b4_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e11",
        "title": "The Buried Melange of Tabr",
        "prose": (
            "Your breathing thins to a dry whistle as cinnamon mist drifts upward toward the gray clouds. "
            "With your death, the sole source of spice on Rakis collapses into centuries of ecological rebirth, "
            "leaving only one monumental hoard hidden beneath the sealed stone vaults of ancient Sietch Tabr. "
            "Guild Navigators, Bene Gesserit mothers, and Tleilaxu masters will tear star systems apart for "
            "that buried mountain of melange unless you decide now who learns its buried coordinates."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Whisper the sealed Tabr cavern coordinates into Siona's ear alone so the rebels hold spice leverage over every faction.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona memorizes every ancient sietch benchmark without blinking, suddenly grasping that control of the hidden hoard lets her dictate peace terms to Guild and Sisterhood alike.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Duncan warns sharply that handing one woman the universe's last spice vault merely paints a billion assassins' targets across Siona's back before sunrise.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Giving Siona the key prevents immediate Guild extortion, yet also tempts her fledgling coalition with the very melange chokehold that corrupted every prior empire on Arrakis.",
                        "next": "b4_a12_e21",
                    },
                ],
            },
            {
                "text": "Refuse to reveal the hoard's location, forcing Guild Steersmen and Ixians to finish navigation machines or perish.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Keeping Tabr's vault sealed behind desert silence guarantees fierce spice scarcity—the exact furnace needed to drive Ixian navigation machines and smash the Guild monopoly forever.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Siona curses your withholding as cruel theatre, insisting the starving worlds of the coming Famine Times deserve mercy rather than one more harsh evolutionary lash.",
                        "next": "b4_a12_e21",
                    },
                    {
                        "text": "Locking away the treasure spares Siona from becoming a spice-baron, yet guarantees ruthless Bene Gesserit and Tleilaxu treasure-hunters will scour the Sareer for centuries.",
                        "next": "b4_a12_e19",
                    },
                ],
            },
            {
                "text": "Split the hoard's cipher between Siona and Duncan so neither faction nor priest can unlock it unilaterally.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dividing the old Fremen seal keys between rebel heiress and immortal swordmaster anchors their alliance in mutual restraint, winning a grudging nod of Mentat appreciation from Duncan.",
                        "next": "b4_a12_e21",
                    },
                    {
                        "text": "Siona scowls at your clever constitutional safeguard, suspecting you split the cipher primarily to guarantee she cannot walk away from Duncan Idaho when the smoke clears.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "The dual key turns Tabr's melange into a balanced trust rather than a tyrant's whip, though both witnesses know even divided fortunes still breed fierce quarrels.",
                        "next": "b4_a12_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e12",
        "title": "Fracture of the Fish Speakers",
        "prose": (
            "Senior Commander Olin picks her way carefully down the wet gorge path under a truce gesture, "
            "her Fish Speaker tunic plastered with river rain and soot. Behind her on the cliffs, signal flares "
            "are already bursting from Onn and the Citadel as garrison commanders across a million worlds split "
            "into furious factions—some demanding vengeance, some proclaiming your resurrection, and others seizing "
            "local treasuries. Olin drops to one knee before your melting hood and begs for one lawful line of succession."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Dissolve the Fish Speaker high command publicly and release every garrison across a million worlds from imperial oaths.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your clear release unbinds the grandest army in human history in one breath; Commander Olin weeps silently as she removes her gilded rank-bars and lays them on the stones.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Olin begs you to reconsider, warning that unloosing millions of battle-trained women without pay or command will turn provincial capitals into warlord fiefdoms by nightfall.",
                        "next": "b4_a12_e21",
                    },
                    {
                        "text": "Dissolving the legions frees the galaxies from centralized terror, yet Siona watches Olin's stunned face and foresees splinter sisterhoods carrying militant memory far into the deep dark.",
                        "next": "b4_a12_e22",
                    },
                ],
            },
            {
                "text": "Instruct Olin to place the Rakis garrisons under Siona and Duncan's civil authority to prevent immediate bloodbath.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Transferring Rakis's garrison chain prevents panicked reprisals in Onn and the Festival City, letting Olin rise with renewed purpose to escort Siona safely past enraged zealots.",
                        "next": "b4_a12_e21",
                    },
                    {
                        "text": "Siona immediately rejects inheriting your police state, snapping at Olin that she will accept truce and disarmament from the legions but never a kneeling imperial guard.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "Channeling the legions through Duncan and Siona stabilizes Rakis through the first chaotic winter, yet plants the tempting seed of a new, gentler Fish Speaker oligarchy.",
                        "next": "b4_a12_e20",
                    },
                ],
            },
            {
                "text": "Remind Olin of Moneo's final calm and tell her that true loyalty now means protecting civilians rather than shrines.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Invoking Moneo's quiet steadiness reaches the sober administrator inside Olin; she salutes solemnly and turns to recall every hot-headed patrol back toward civic granaries and clinics.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "Younger guards listening on Olin's open wrist-link cry heresy at placing bread ahead of Siaynoq, forcing the senior officer to mute her channel in bitter embarrassment.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Turning the Fish Speakers toward civic mercy eases the coming Famine Times on Rakis, though distant sectors will still fracture into competing cults claiming Moneo's true mantle.",
                        "next": "b4_a12_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Plant an unmistakable harmonic seal in Olin's memory so she carries your decree of peace to the Citadel.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your last precision-tuned cadence burns cleanly into Olin's speech centers, ensuring she will deliver your dissolution order verbatim before every wavering commander in Citadel Command.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Siona catches the unnatural sheen in the officer's eyes and rebukes you coldly, asking whether even your farewell to tyranny had to lean on vocal compulsion.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "Securing Olin's compliance halts an immediate civil war on Rakis, yet leaves a haunting certainty that future priests will treat her exact words as sacred scripture.",
                        "next": "b4_a12_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e13",
        "title": "Vultures of Ix, Tleilax, and the Guild",
        "prose": (
            "\"When the sole merchant of spice stops breathing, every navigator in orange gas smells the death "
            "of his own kind.\" —from Guild Steersman Secret Dispatch, 13,724 AG. Through dying flickers of "
            "oracle sight, you feel orbital corridors snapping awake above Rakis. Ixian technicians hurry "
            "mechanical navigation spheres toward waiting heighliners, Tleilaxu Masters ready secret axolotl "
            "tanks to synthesize melange, and Bene Gesserit watchers calculate how to harvest Siona's blood "
            "before the shattered Imperium splits apart."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Tell Duncan and Siona to welcome Ixian navigation machines so no future Guild can ever cage mankind's travel.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan grimaces at honoring Butlerian-bordering machines, yet sees the strategic truth at once: once any ship crosses foldspace without melange, no tyrant can hold the stars hostage.",
                        "next": "b4_a12_e21",
                    },
                    {
                        "text": "Siona challenges your endorsement of Ix, reminding you sharply that the same technocrats forged Hwi Noree inside a no-globe and would happily swap one monopoly for another.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "Blessing Ixian navigation breaks the ancient Spacing Guild forever, yet quietly accelerates the mechanical no-ship race that will scatter both saviors and ruthless predators into uncharted dark.",
                        "next": "b4_a12_e17",
                    },
                ],
            },
            {
                "text": "Warn Siona specifically against Tleilaxu ghola traps and Bene Gesserit breeding ledgers poised to claim her descendants.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your sharp counsel puts steel into Siona's resolve; she looks down at Duncan's ghola scars and vows no Sisterhood matron or Tleilaxu master will ever catalogue her line.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "Duncan interrupts harshly, asking what moral ground you hold to condemn genetic brokers when your own Citadel kept breeding tables running for thirty-five unbroken centuries.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Forewarning Siona buys her immediate circle precious generations of independence, though both she and Duncan suspect the patient Sisterhood will still outwait every mortal oath.",
                        "next": "b4_a12_e21",
                    },
                ],
            },
            {
                "text": "Let Guild, Ix, Tleilax, and Sisterhood tear at one another unchecked so no single power can rebuild your throne.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving the great factions locked in ruthless rivalry guarantees a fractured, messy century where no single power holds enough force to block humanity's outward surge.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Duncan protests that unmanaged faction warfare will burn defenseless border planets long before Guild Steersmen run out of orange spice gas in their orbiting tanks.",
                        "next": "b4_a12_e21",
                    },
                    {
                        "text": "Refusing to name a favored steward looks like cold indifference from your melting cowl, yet Siona recognizes the wild survival instinct behind letting predators check predators.",
                        "next": "b4_a12_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the final glimmer of Guild navigator collapse to show Siona where Tleilaxu synthetic spice will emerge.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "One razor-bright shaft of dying oracle sight illuminates secret Tleilaxu vats and Ixian drydocks centuries ahead, handing Siona priceless foresight into the post-melange economy before darkness closes.",
                        "next": "b4_a12_e21",
                    },
                    {
                        "text": "Straining past your own deathbed threshold tears another pale crack through your cheeks, spilling thick blue vapor that forces Duncan to drag Siona back from toxic fumes.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Revealing how Tleilaxu tanks will eventually break Dune's monopoly stuns Duncan—confirming that even the sacred spice was only ever scaffolding for something larger than Arrakis.",
                        "next": "b4_a12_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e14",
        "title": "Exodus of the Ten Thousand Sandtrout",
        "prose": (
            "With a long, shuddering sigh like shifting erg dunes, the entirety of your lower flank breaks open "
            "into living motion. Ten thousand sleek, copper-brown sandtrout detach at once from the collapsed "
            "imperial husk, rippling over wet river stones in an unstoppable tide. Driven by ancestral thirst, "
            "they avoid the deep rapids and pour across the gravel spit toward the dry rim of the Sareer—and "
            "inside every fleeing vector flickers a tiny, captive pearl of your dreaming awareness."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Send the whole ten-thousand-strong tide cleanly toward the Sareer dunes to restore Shai-Hulud across green Rakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A shimmering river of sandtrout crests the dry gravel ridge and disappears into warm Sareer dust, sealing the inevitable rebirth of giant sandworms across your green planet.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "Siona steps backward as the living wave brushes her boots, shuddering at the uncanny unity of ten thousand blind creatures fleeing water with one synchronized purpose.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Releasing the full tide empties your collapsing chest in seconds, yet guarantees that every future Maker born on Rakis will dream silently of the Golden Path.",
                        "next": "b4_a12_e18",
                    },
                ],
            },
            {
                "text": "Tell Siona softly that each escaping sandtrout carries a sleeping shard of your mind into an endless dream.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Awe stills Siona's fury as she watches a straggling sandtrout pause briefly by her heel before burrowing dry sand—witnessing a god scatter himself into wild ecology.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Duncan recoils with a horrified curse, swearing that trapping your own eternal awareness inside mindless worms sounds less like salvation than the cruelest purgatory ever devised.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Confessing the pearls of awareness leaves Siona with an eerie lifelong reverence for the returning desert, wondering whenever sand blows whether the Tyrant still dreams beneath.",
                        "next": "b4_a12_e22",
                    },
                ],
            },
            {
                "text": "Hold back a handful of dying membranes beside your chest to witness the tide disappear without speaking a word.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "In hushed Fremen silence you watch your vast body return drop by drop to the desert cycle, honoring Liet-Kynes and Chani without one needless syllable of royal pride.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "The sudden quiet unnerves watching Fish Speakers on the ridge, who begin shouting that the river has swallowed their Emperor whole and demand boats launch downstream.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "Letting the exodus pass unnamed ensures no priesthood can capture the living vectors tonight, giving the tiny creatures the quiet head start needed to seal Rakis's springs.",
                        "next": "b4_a12_e17",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Sing the deep thumper-cadence of ancient Sietch Tabr through your dying ribs to guide the sandtrout home.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A rhythmic, earth-deep pulse reverberates through damp gravel straight into dry bedrock; the entire ten-thousand-strong swarm accelerates in flawless desert unison toward the warm heart of the Sareer.",
                        "next": "b4_a12_e22",
                    },
                    {
                        "text": "The resonant bass tremor rattles Duncan's knees and shakes loose pebbles from the shattered bridge piers, reminding every witness that you were Fremen long before you were Emperor.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Guiding the exodus with the rhythm of the Makers restores a fierce, ancient music to Arrakis—yet seals the death of every soft green valley Moneo once walked.",
                        "next": "b4_a12_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e15",
        "title": "Last Council of the Ancestral Swarm",
        "prose": (
            "As the sandtrout depart and your colossal form shrinks back toward frail gray ash, the vast inner "
            "auditorium of Other Memory grows piercingly bright one final time. Harum the ancient pharaoh bows "
            "in quiet dismissal; Stilgar stands tall with crysknife sheathed; Ghanima smiles without grief; and "
            "Paul Muad'Dib holds Chani's brown hand across the golden dust of memory. Billions of ancestral "
            "voices hush together to watch the boy who carried their terrible treaty reach the end of his watch."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Thank Harum, Paul, and Chani for holding the line against Abomination and release the inner council into stillness.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Three thousand five hundred years of crowded voices recede like an ebbing Caladan tide, leaving pure solitary peace inside your skull as Chani's gentle smile fades last.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "A stray cluster of ancient conquerors and greedy Harkonnen echoes rails fiercely against dissolution, requiring one final spasm of sovereign will to seal them quietly away.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Dissolving the ancestral treaty frees you from an endless parliament of ghosts, yet Siona notices the uncanny smile touching your scorched lips and wonders whom you spoke to.",
                        "next": "b4_a12_e19",
                    },
                ],
            },
            {
                "text": "Ask Paul Muad'Dib silently whether the three-millennia sacrifice atoned for the sixty-one billion slain in his Jihad.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your father's memory offers no cheap absolution—only a solemn, desert-born bow acknowledging that you finished the terrible bridge he lacked the ruthlessness to walk himself.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Stilgar's gruff ancestral echo interrupts sharply, reminding both father and son that dead men cannot spend the living's blood to balance cosmic ledgers in the dark.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Seeking Paul's judgment confirms how deeply the boy from Sietch Tabr still lived inside the Worm, leaving an unspoken mercy hanging over the damp gravel bank.",
                        "next": "b4_a12_e17",
                    },
                ],
            },
            {
                "text": "Turn away from every royal ghost and cling solely to Chani's desert lullaby and Ghanima's childhood laughter.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sietch warmth fills your fading senses like baked spice-bread in a safe cave, washing away centuries of imperial blood so only a mortal twin's love remains.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Retreating into childhood sweetness makes your exterior voice drop to an indecipherable Fremen whisper, frustrating Duncan as he leans closer to catch your final words.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Choosing simple kinship over emperors and pharaohs seals the purest human kernel inside your departing consciousness, guarding it against millennia of lonely dreaming beneath the sand.",
                        "next": "b4_a12_e18",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Fold the entire ancestral symphony into a single crystalline chord to carry unbroken into the desert dream.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Billions of human lives—Fremen water-masters, Bene Gesserit mothers, Caladan sailors, and Harum's scribes—harmonize cleanly into one luminous pearl of remembrance that no ocean can ever drown.",
                        "next": "b4_a12_e17",
                    },
                    {
                        "text": "Compressing the whole human past into one dying spark sends violent silver fire behind your irises, drawing an involuntary gasp from Siona as smoke leaps off your brow.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Keeping the vast human chorus intact preserves wisdom across the coming worm-sleep, yet guarantees your dreaming fragments will feel humanity's joys and sins forever beneath the dunes.",
                        "next": "b4_a12_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e16",
        "title": "Ridulian Crystals Beneath Dar-es-Balat",
        "prose": (
            "\"We found his voice buried deeper than any temple vault, carved on ridulian paper that mocked our "
            "cleverness fifteen centuries after his death.\" —from Bene Gesserit Chapterhouse Archive Note. "
            "Far beneath the wind-scoured floor of Dar-es-Balat lies your no-room archive: ten thousand pages "
            "of confessions, warnings, and ironies waiting in silence. As blue smoke thins around your shrinking "
            "shoulders, you weigh how much truth to leave exposed for the Sisterhood and future scholars to decipher."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_siona",
        "options": [
            {
                "text": "Drop one cryptic hint about Dar-es-Balat's no-room so Siona knows your honest testament awaits a wiser age.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona catches the dry irony in your whisper and memorizes the desert name, realizing your buried journals are a long-fuse dialogue aimed straight at future Bene Gesserit minds.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "She scoffs that a dead tyrant still trying to win arguments with scholars fifteen hundred years ahead proves your vanity outlived even your seven-meter hide.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Seeding the clue ensures the Sisterhood will eventually uncover your unvarnished grief and philosophy—forcing them to confront the very lesson Lady Jessica once feared to accept.",
                        "next": "b4_a12_e20",
                    },
                ],
            },
            {
                "text": "Leave Dar-es-Balat completely unmentioned so the archive sleeps undiscovered until humanity outgrows worship.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence protects the crystal vaults from immediate priests and scavengers, letting centuries of sand bury your confession until minds sharp enough to laugh at gods unearth it.",
                        "next": "b4_a12_e19",
                    },
                    {
                        "text": "Keeping your own defense sealed means Siona's generation will remember only the monster on the royal cart, cursing your name across every tavern from Rakis to Ix.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Accepting immediate infamy in exchange for distant honesty mirrors every hard choice of your reign, earning a quiet, inward nod from Lady Jessica's ancestral shadow.",
                        "next": "b4_a12_e18",
                    },
                ],
            },
            {
                "text": "Challenge Siona to write her own unsparing chronicle rather than letting Bene Gesserit historians own the story.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona lifts her chin with fierce pride, swearing that the oral songs of free rebels will travel farther across the Scattering than any carefully edited Chapterhouse scroll.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Duncan mutters dryly that victors always swear to tell the blunt truth until their own grandchildren start polishing rough murders into noble founding epics.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Urging competing histories ensures no single sacred text can harden into dogma, setting oral rebellion against buried crystal truth across the centuries to come.",
                        "next": "b4_a12_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Etch one unforgettable Bene Gesserit maxim into Siona's ear to warn future Reverend Mothers away from false certainty.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every syllable rings with Sisterhood precision yet turns their ancient craft against orthodoxy itself; Siona shivers, knowing that sentence will echo in Bene Gesserit corridors for millennia.",
                        "next": "b4_a12_e18",
                    },
                    {
                        "text": "Feeling the faint brush of Sisterhood technique against her nerves makes Siona recoil sharply, warning you never to plant mental seeds in an Atreides who broke free.",
                        "next": "b4_a12_e20",
                    },
                    {
                        "text": "Leaving that sharp paradox in living memory bridges Dar-es-Balat's sealed crystals with Chapterhouse's distant reckoning, ensuring your final critique of power outlives every throne.",
                        "next": "b4_a12_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e17",
        "title": "Hunger of the Pent-Up Stars",
        "prose": (
            "Above the rain-heavy clouds, you feel the invisible tension of three thousand five hundred years "
            "finally snapping loose. For millennia you forbade travel, pinned populations to quiet agrarian "
            "villages, and starved humanity of motion until the craving for open distance burned deeper than "
            "blood. Now famine and collapse will throw open the gates of the Old Imperium, hurling trillions "
            "outward into the trackless dark—far past any single empire, prophet, or killing machine."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_siona",
        "options": [
            {
                "text": "Embrace the coming Scattering wholeheartedly, welcoming the wild outward explosion even at the price of the Famine Times.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your dying spirit leaps outward with the first bold starships breaking past Guild boundaries, celebrating a species grown too vast and unruly for extinction ever to catch.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Duncan listens to your feverish prophecy of mass exodus with dark unease, grieving the millions of ordinary villages that will starve while bold fleets race toward unknown suns.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Willing the Scattering into full torrent seals the supreme victory of Leto's Peace—even as distant dark lanes promise strange, fierce human branches returning centuries hence.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Urge Siona and Duncan to organize grain convoys and refugee charters so the exodus begins in courage rather than slaughter.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Practical mercy steadies both survivors on the gravel bank; Duncan immediately begins listing loyal Fish Speaker quartermasters who can open Citadel granaries before panic ignites riots.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Siona warns honestly that no single council on Rakis can police a million frantic worlds, yet promises to anchor every port her coalition can still reach.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Tempering the explosion with human compassion softens the cruelest edge of the Famine Times, though too much comfort on core worlds may slow the furthest pioneer waves.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "Acknowledge the terrifying weight of stasis you imposed and ask whether any lesser prison could have sparked this hunger.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Voice cracking to a dry whisper, you leave the moral verdict open to the free millions now lifting anchor—refusing to demand absolution from the species you bruised.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Siona stares down at your shrinking torso without flinching, telling you no monster gets to call his cage noble simply because the prisoners finally broke the bars.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Holding both necessity and guilt together without flinching clears the last vanity from your dying mind, leaving only the wind rushing outward toward unmarked galaxies.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast one final sweeping glance to the very edge of the Scattering before Siona's shadow closes your sight forever.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Streams of uncountable ships burst outward like windblown desert seeds into silver fog where even a god cannot follow—absolute, luminous assurance that mankind lives forever.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "The sheer blinding distance burns away your last remaining strength, collapsing your blistered shoulders flat against wet pebbles while blue smoke coils skyward in one tall plume.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Seeing humanity vanish past your own horizon gives you the rarest emotion known to any oracle: the breathtaking freedom of truly not knowing what comes next.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e18",
        "title": "Compact Over Wet Gravel",
        "prose": (
            "Rain eases to a fine mist drifting between the wet gorge walls. Beside your cooling remains, Siona "
            "Atreides wipes blue-tinted soot from her brow while Duncan Idaho retrieves his drenched cloak and "
            "lays it lightly across her trembling shoulders. Neither of them wanted the other's burden—she bred "
            "for rebellion, he reborn from dead Caladan—yet in the sudden quiet after three millennia of one "
            "voice, their eyes meet over the wet gravel to decide what mortal shape tomorrow will wear."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Give your quiet blessing to their partnership, hoping their descendants spread the hidden Atreides shield everywhere.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For once neither rebel snaps back; Siona clasps Duncan's scarred wrist briefly in quiet defiance and solidarity, knowing their unseen lineage will walk beyond every future oracle.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Siona lets out an exasperated half-laugh through her exhaustion, warning you not to assume two stubborn survivors will fulfill a single neat line of your breeding scrolls.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Your gentle benediction seals an extraordinary human bond on the edge of ruin—uniting the first house swordmaster and the last free daughter against every hungry faction above.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Encourage them to forge a grounded secular republic on Rakis that rejects god-kings and prophetic priests alike.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan's eyes brighten with quiet resolve as he pictures mortal councils debating laws without spice-trance decrees, while Siona nods once toward the distant towers of Onn.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Siona warns that building any capital institution invites new bureaucrats and priests within two generations, insisting they must keep power broken small and fiercely accountable.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Planting the dream of a mortal republic gives Rakis a steady hearth during the Famine Times, even while bolder ships carry freer variants of Atreides blood far outward.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "Tell them to leave thrones and capitals behind altogether and walk as Zensunni wanderers among free worlds.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The old Zensunni restlessness lights up Siona's dark gaze; she smiles for the first time in the gorge, picturing horizons where nobody knows the Atreides name at all.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Duncan hesitates, feeling the old sworn guard's weight pulling him back toward the panicked civilians of Rakis who still need someone steady to hold the peace.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Counseling exile over rule strips away the last imperial temptation on the river bank, leaving open whether duty or wanderlust claims their hands tomorrow morning.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e19",
        "title": "First Dry Wind From the Sareer",
        "prose": (
            "As afternoon light breaks pale and copper through ragged rainclouds, a warm, sand-scented gust sweeps "
            "down off the walled Sareer rim and cuts cleanly through the damp canyon fog. Already the escaping "
            "sandtrout are sealing subterranean water seams miles away, drinking rivers into silent mineral crusts. "
            "Rakis's brief green dream is ending; within three centuries golden ergs will reclaim the Festival "
            "City, and giant sandworms will breach open sand again under twin moons."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Breathe that dry cinnamon-sharp gust deep into your failing lungs and welcome Arrakis home.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm desert grit brushes your scorched cheeks like Stilgar's weathered hand; the long ecological circle closes cleanly as the first dry dust settles over rain-dark gravel.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Siona shields her eyes against the sudden biting gust, mourning the green river meadows she grew up beside even as she accepts the harsh truth of Rakis's soil.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Welcoming the returning dunes feels like homecoming to the last living worm, yet quietly announces the slow, ruthless desiccation that will reshape every city on the planet.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Remind Siona of ancient Fremen water-discipline so the people of Rakis survive when the rivers vanish back underground.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Passing on real desert craft—catchbasins, windtraps, and honest stillsuits—sweeps away the hollow pageantry of Museum Fremen, giving Siona's generation genuine tools to endure.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Duncan smiles wryly at how quickly soft imperial citizens will rediscover the price of a thimble of water once the royal irrigation pumps sputter dry.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Teaching survival over myth honors Liet-Kynes and Chani alike, though Siona knows harsh desert necessity will once again forge fierce, unforgiving tribes across the dunes.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "Wonder quietly whether humanity even needs Dune anymore once melange grows in tanks and ships cross dark space freely.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Accepting that even sacred Arrakis may one day become only one wild desert world among millions breaks the final spell of cosmic centrality forever.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Siona looks back toward the towering Sareer wall and disagrees quietly, sensing that wherever sandworms rise carrying your dreaming shards, pilgrims and conquerors will still come.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Letting go of Dune's eternal supremacy brings a cool, detached clarity to your final minutes, freeing the planet itself from being humanity's sole golden chain.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Feel through bare gravel the exact subterranean tremor where the first escaped sandtrout seal the Idaho aquifer.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Deep beneath wet basalt, a thousand leathery membranes lock tightly around cool springs; you feel the first tiny dry heartbeat of the new Arrakis pulsing safely back through your bones.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "That distant subterranean tug pulls another silent sigh of blue mist from your shriveled chest, leaving Siona gripping Duncan's arm as the earth seems to breathe beneath them.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Sensing the aquifer seal proves your metamorphosis has already outlived your flesh, turning the very river that burned you into the cradle of tomorrow's Shai-Hulud.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e20",
        "title": "The Pearl of Endless Dream",
        "prose": (
            "Your vast outer shell is almost gone—collapsed into dry, spice-scented husks flaking slowly away "
            "in the canyon breeze. Sight dims to soft amber rings around Siona's crouched silhouette as your "
            "consciousness contracts inward into a single luminous bead. No longer emperor, prophet, or judge, "
            "you feel yourself poised at the threshold of the endless dream, holding one final quiet choice "
            "about what human memory to carry down into the dark sand."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Carry Hwi Noree's gentle laughter and Moneo's quiet faithfulness as the core warmth inside your endless dream.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ache of three lonely millennia softens into a warm, human radiance around your shrinking core—proof that love reached even the unreachable God Emperor before the dark closed.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Clinging to mortal tenderness pulls one last involuntary tremor across your gray lips, leaving Duncan silently weeping beside the dying shell of his oldest enemy.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Sealing Hwi's tenderness into the dreaming pearls guarantees that the worms of future Rakis will carry not mere cold statecraft, but an echo of uncalculating grace.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "Carry the disciplined vigil of the Golden Path so every sleeping sandworm remains a silent watchman over humanity.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your remaining awareness crystallizes into clear desert amber—calm, patient, and bound forever to the ecological pulse of the planet you remade for human survival.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Even at the edge of sleep, that tireless vigilance refuses full rest, binding ten thousand tiny fragments of your soul to watch dunes shift through lonely geological ages.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Turning the dream itself into a quiet covenant fulfills Secher Nbiw completely, leaving the mortal world free while your scattered watchmen sleep beneath the sand.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Release ego, name, and throne completely so the pearl dissolves into pure wordless desert wind.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every heavy title—Duke, Messiah, Tyrant, Worm—flakes away like scorched membrane in cool air, granting you the deep, unburdened sleep denied since nine-year-old Jacurutu.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Siona watches the fierce blue glow fade cleanly out of your shrinking eyes and feels a sudden, strange vertigo at seeing thirty-five centuries go utterly quiet.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Surrendering ego spares your scattered pearls from endless regret, though tiny unconscious sparks of Atreides memory will still shimmer faintly whenever future Makers breach.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor one clear thread connecting Sietch Tabr's boy, Harum's calm, and Hwi's garden inside the sleeping pearl.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Childhood sand, pharaonic poise, and mortal love fuse into a single indestructible bead of consciousness—neither mad Abomination nor sterile god, simply an unbroken human witness.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Holding such vivid human continuity intact through the dissolution costs a last sharp flare of pain, wrinkling your fading brow before total serenity settles over your face.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Centuries later, when a lone desert prophet looks into a giant worm's eye on dry Rakis, that exact intact spark will look quietly back from the dunes.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e21",
        "title": "Severed Cables Over the Idaho",
        "prose": (
            "You tilt your fading gaze upward one final time toward the high suspension span broken raggedly "
            "above the gorge. Torn steel cables sway like dark pendulums against clearing slate sky while the "
            "Idaho River foams steadily over drowned stone below. Three thousand five hundred years of forced "
            "peace end on a snapped bridge engineered by your own daughter-of-blood and your immortal swordmaster—"
            "a stark iron equation balancing one monster's fall against the survival of an entire species."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Accept the shattered bridge as the fitting monument to a tyranny built specifically to be overthrown.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A dry, genuine whisper of Atreides irony touches your failing breath; Duncan catches your upward glance toward the broken cables and understands the final bitter joke at last.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Looking up at the blasted span still brings a harsh flinch to Duncan's jaw as he remembers Hwi's carriage tipping over the edge into gray canyon air.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Naming the ruined bridge your truest monument denies future priests any gleaming marble tomb, leaving only broken iron and rushing water to teach the price of peace.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Mourn the innocent blood spilled across thirty-five centuries and admit that peace enforced by dread always scars.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your unvarnished remorse settles quietly across the wet gravel; Duncan lowers his head in solemn respect for a ruler who refused to die wrapped in self-flattery.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Siona answers softly that remorse at the finish line cannot return a single rebel executed in Onn's plazas, yet her hand loosens from the hilt at her belt.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Confessing the real cost of your Peace ensures no honest chronicler can turn Leto II into a clean saint—preserving the vital human revulsion against absolute power.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "Measure the cold river's persistence and trust that humanity will learn to cross its own chasms without royal roads.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Listening to the steady rush of water over basalt anchors your final breath in nature rather than empire; no road lasts forever, yet living feet always find new crossings.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Above on the broken parapet, bewildered Fish Speaker sentries still peer down for orders, reminding you how painfully slow ordinary humans are to step off paved stone.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Trusting unguided human crossings completes the long journey from Caladan's feudal harbor to a boundless universe where no Royal Road defines the horizon.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e22",
        "title": "Mercy of the Unseen Horizon",
        "prose": (
            "The last silver threads of prescience flicker and go out like embers touching rain. For the first "
            "time since nine-year-old twins trembled inside Sietch Tabr, no locked corridor of tomorrow crowds "
            "behind your eyes. Siona stands before you utterly opaque, Duncan beside her unmeasured, and beyond "
            "the canyon walls an entire galaxy breathes inside clean darkness—free at last from Kwisatz Haderach, "
            "Guild oracle, and mechanical hunter alike."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Welcome total blindness to tomorrow as the sweetest mercy granted to any Atreides since old Caladan.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pure, startled wonder washes through your cooling chest as every second arrives unscripted again—a gift Paul Muad'Dib lost on Arrakis and never once recovered alive.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Even welcoming blindness leaves one fleeting primal reflex tugging at your temples, a centuries-old habit of watching for cliffs finally surrendering to open night.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Smiling into genuine surprise moves Siona deeply; she realizes at last that the loneliest punishment of your godhood was never being surprised by another human heart.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Whisper Count Fenring's forgotten name alongside Siona's, honoring every unseen blind spot that saved human freedom.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Linking the ancient genetic near-miss to Siona's perfected shield completes a four-book symmetry—proving that humanity's salvation always lived in what perfection failed to predict.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Siona frowns at the archaic Corrino-era name she barely recalls from history tapes, while Duncan nods slowly in sudden recognition of the deadly little killer from Arrakeen.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Honoring the blind spots of history strips prophecy of its crown once and for all, sealing the final triumph of human contingency over iron determinism.",
                        "next": "b4_a12_e23",
                    },
                ],
            },
            {
                "text": "Warn Siona with your faintest breath that freedom without vigilance can still summon new prophets back from the dark.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona answers your whispered caution with a fierce, solemn nod—swearing never to let her own rebellion harden into a new priesthood waiting for a second messiah.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Duncan lays a steady hand on Siona's shoulder and tells you softly to rest; the living must carry their own vigilance now without another sermon from the grave.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Your last warning lands like dry salt on open gravel, reminding every witness that the Golden Path is never finished—only kept alive one stubborn choice at a time.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Extinguish the final spark of Kwisatz Haderach sight intentionally so your death seals the oracle age shut.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "With deliberate sovereign mastery you fold the entire radiant lattice of time down to a single dark point and snuff it clean—ending the age of oracles by your own will.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "A soft crackle of blue static dances once across your silver eyebrows as the inner sight dies forever, leaving Siona blinking against the sudden stillness of the gorge.",
                        "next": "b4_a12_e23",
                    },
                    {
                        "text": "Choosing blindness at the pinnacle of oracle power turns your death into the final liberating seal—ensuring no future prophet can ever inherit the lock you just broke.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a12_e23",
        "title": "Grand Judgment of the Golden Path",
        "prose": (
            "\"Do not weep for the Worm who fell at the Idaho Bridge; look instead to the uncounted stars where "
            "no oracle can follow your children's footsteps.\" —from The Stolen Journals, Final Entry. "
            "The last curling ribbon of blue spice-smoke lifts from your cooling brow into clearing canyon air. "
            "Ten thousand sandtrout have vanished into the warm Sareer; Fish Speaker rule cracks across a million "
            "worlds; Siona and Duncan stand side by side above wet gravel. Draw one final breath and commit the "
            "Grand Judgment of the Golden Path."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Commit your final breath to the Great Scattering and Siona's unseen bloodline, loosing humanity forever across the dark.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your eyes close in triumphant calm as Siona lifts her face to the breaking clouds; across a million worlds the great cage springs open and mankind pours beyond reach.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Even as the exhilarating shockwave of freedom rips through the Old Imperium, the harsh crucible of the Famine Times demands every ounce of courage Siona and Duncan possess.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Letting go completely seals the supreme gamble of four chronicles—trusting an unpredicted, unruly human species to outlive every god, hunter-seeker, and empire yet unborn.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Commit your scattered consciousness to the returning dunes and pearls of Shai-Hulud, keeping silent ecological vigil over Rakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Warm Sareer dust answers your final heartbeat as your awareness slips cleanly into ten thousand burrowing vectors—binding the desert's resurrection to an endless, dreaming covenant.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Watching the last gray husks flake away on wet pebbles, Siona feels the arid wind already shifting across the gorge as Rakis begins its fierce return to Arrakis.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Entering the endless dream beneath the sand honors Liet-Kynes, Chani, and Stilgar across three and a half millennia, turning your death into the living pulse of future Makers.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "Commit your last human thought to Hwi Noree's grace, Moneo's devotion, and a mortal future free of tyrants.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Gentle human memory outshines three thousand years of iron godhood at the finish; Duncan rests a quiet hand on Siona's arm as the boy from Tabr finally finds rest.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Dying as a grieving mortal rather than an unfeeling monument complicates every rebel's hatred, leaving Siona to carry both warning and unexpected compassion into the new republic.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Choosing simple human warmth at the precipice of silence affirms what three millennia of metamorphosis could never erase: the fragile heart that made humanity worth saving at all.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Balance every axis of the four-book journey—Desert Way, Voice, Memory, and Unseen Contingency—into the final Golden Path verdict.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": "From Castle Caladan's Gom Jabbar through Sietch Tabr, the Stone Burner, Jacurutu, and the Idaho Gorge, every discipline resolves into one luminous verdict as your final breath fades.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "Three thousand five hundred years of agony, restraint, and ruthless vision weigh cleanly on the scales of history, releasing Siona and Duncan into the uncharted horizon beyond.",
                        "next": "b4_a12_e24",
                    },
                    {
                        "text": "At the exact instant your inner sight yields wholly to Siona's clean shadow, the Quartet reaches its silent summit—where prophecy ends and human destiny begins unbound.",
                        "next": "b4_a12_e24",
                    },
                ],
            },
        ],
    },
]

