#!/usr/bin/env python3
"""Book II (Dune Messiah) · Arc 04: The Stone Burner & The Eyeless Emperor.

24 bespoke SweepWeave 0.1.9 encounters (b2_a04_e01 .. b2_a04_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b2_a04_e01",
        "title": "The White Flash Beneath Otheym's House",
        "prose": (
            '"No oracle survives his own perfection unscathed; the snare closes most swiftly around the foot that knows every stone." '
            "--Princess Irulan, The Arrakeen Catastrophe.\n\n"
            "The packed earth beneath Otheym's mudbrick courtyard heaves upward with a wet atomic crack. "
            "Violet-white J-rays lance straight from the buried Stone Burner, searing your corneas before your eyelids can twitch shut. "
            "A wall of superheated masonry slams into your ribs while the acrid stench of scorched flesh blooms inside your stillsuit mask. "
            "Through roaring deafness you hear Stilgar bellowing orders as the vision snaps taut around your skull."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Drop flat behind the shattered courtyard cistern and shout exact coordinates for Stilgar's guard to evacuate the lane.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even blinded, your tactical call pulls six Fedaykin out of the collapsing doorway before the roof joists fall. Stilgar reaches your shoulder through drifting ash, awed that your desert instincts outran the flame.",
                        "next": "b2_a04_e09",
                    },
                    {
                        "text": "Smoke chokes your throat mid-command while shockwaves scatter your guards across the narrow alley. Stilgar drags you behind a fallen pillar, cursing that an Emperor had no business entering a slum ambush.",
                        "next": "b2_a04_e10",
                    },
                    {
                        "text": "Your precise warning saves the flank squad, yet Hayt notes from the smoke how your fingers never once reached for your burning face—as though you had rehearsed this catastrophe long before dusk.",
                        "next": "b2_a04_e11",
                    },
                ],
            },
            {
                "text": "Stand upright amid the falling adobe dust so the surviving guards witness Muad'Dib unbroken by atomic treachery.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Plaster rains across your cloak as you plant your boots on cracking sandstone. Cries of terror along the courtyard wall stiffen into fierce Mahdist discipline when soldiers see their Emperor still standing.",
                        "next": "b2_a04_e10",
                    },
                    {
                        "text": "A second thermal gust hurls red grit across your exposed face and staggers you against a broken beam. Stilgar seizes your arm roughly, snarling that imperial theater wastes water and blood alike.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "The young priests in the escort drop to their knees praising a miracle, while Hayt's gleaming steel lenses record the subtle tremor in your calves—proof that your poise rests on sheer willpower.",
                        "next": "b2_a04_e09",
                    },
                ],
            },
            {
                "text": "Seal your nose plugs against radioactive dust and reach for your crysknife to check for Face Dancer assassins.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your blade clears its sheath in a whisper as prana-bindu balance anchors your stance against shifting rubble. Two lurkers near the collapsed archway freeze at the sheer lethality of your blind poise.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "Searing pain behind your brow steals a fraction of your swing, driving the crysknife tip harmlessly into falling brickwork. Stilgar tackles you clear of a toppling lintel before shrapnel strikes.",
                        "next": "b2_a04_e09",
                    },
                    {
                        "text": "No Face Dancer springs from the smoke; the conspirators never intended a knife fight here. Hayt murmurs beside you that the burner itself was only the opening move of a crueler trap.",
                        "next": "b2_a04_e10",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Lock your awareness onto the remembered track of this second so every falling brick maps itself inside darkness.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The blazing void collapses into crystalline geometry remembered down to every hovering cinder. You sidestep a plunging stone beam by two inches, leaving Stilgar speechless beside your charred, unblinking sockets.",
                        "next": "b2_a04_e09",
                    },
                    {
                        "text": "Forcing your fractured nerves into total oracle lock sends a white-hot spike through your temples. You clear the falling wall, yet taste copper blood as prescience demands absolute obedience to its script.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "Everything aligns with terrifying accuracy except a faint smear of gray shadow near the rear alley—a smudge that tells you Navigator Edric's hidden veil was braided directly into this blast.",
                        "next": "b2_a04_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e02",
        "title": "Two Smoking Sockets in the Ash",
        "prose": (
            "The blast roar fades into the crackling hiss of vitrified sandstone and the high, ragged cries of blinded men. "
            "Inside your skull, the twin coals where your blue-within-blue eyes once lived send thin curls of burnt vapor into the hot wind. "
            "Ash settles across your cheeks like funeral dust while Stilgar splashes precious catchpocket water onto a linen strip to bind your brow. "
            "From every side, surviving Fedaykin press closer, horrified by the smell of roasted vitreous fluid clinging to their Padishah Emperor."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Stay Stilgar's hand and tell him to pour that clean water across the burns of the wounded commando beside you.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar hesitates only a heartbeat before shifting the damp cloth to the groaning Fedaykin's face. A quiet shudder of old sietch reverence passes through the circle despite the smoking sockets beneath your brow.",
                        "next": "b2_a04_e10",
                    },
                    {
                        "text": "Stilgar refuses flatly, pressing the cool strip against your forehead by force. He reminds you sharply that the Naib of Naibs owes his survival to the tribe before he plays the martyr.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "The wounded guard weeps gratitude through blackened lids, yet an older Fremen in the shadows mutters that a blind man's water generosity only hastens the desert custom awaiting both of you.",
                        "next": "b2_a04_e12",
                    },
                ],
            },
            {
                "text": "Accept the damp bandage silently and command Stilgar to seal the entire Old Gap quarter under martial cordon.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The wet linen hisses softly against charred flesh as Stilgar barks cordon orders into his wrist com. Within minutes, thopters ring the smoking district and freeze every witness inside the blast radius.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "Your stern imperial order sets off panicked scuffles at the slum barricades where Fremen families curse the soldiers. Stilgar warns you that sealing the quarter spreads rumors faster than the fire.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "While the linen cools your temples, you realize the cordon traps innocent weavers and veterans while the real architect—the Face Dancer wearing Lichna's stolen shape—slipped away long before detonation.",
                        "next": "b2_a04_e10",
                    },
                ],
            },
            {
                "text": "Leave your seared sockets bare to the afternoon glare so no rumor can twist the truth of your wound.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You wave the cloth aside and turn your blackened, smoking hollows toward the pale Arrakeen sky. Hardened veterans swallow hard, recognizing a fierce desert defiance no palace veil could ever counterfeit.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "Hot alkali grit bites straight into raw optic tissue, wringing an involuntary grimace across your jaw. Stilgar curses softly and pulls your hood forward himself to shield the court from panic.",
                        "next": "b2_a04_e10",
                    },
                    {
                        "text": "Word races toward the Keep faster than your thopter, stripping Chani of any gentle warning; when she hears of the bare smoking sockets, her fury will burn straight through every council chamber.",
                        "next": "b2_a04_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Dampen the raging optic nerves through prana-bindu control and steady your breathing to a calm desert cadence.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Muscle by muscle you isolate the shrieking nerves behind your cheekbones, shutting down shock before it clouds your judgment. Stilgar stares at your relaxed fingers, whispering that no ordinary flesh endures J-ray fire.",
                        "next": "b2_a04_e10",
                    },
                    {
                        "text": "Your metabolic shutdown blunts the agony, yet leaves your pulse dangerously slow in the baking crater wind. Stilgar grips your collar in alarm until your chest draws a deliberate, resonant breath.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "Suppressing the pain grants razor clarity, yet the eerie serenity on your scorched face unnerves your escort more than screaming would have; men begin wondering whether Muad'Dib remains human at all.",
                        "next": "b2_a04_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e03",
        "title": "The Sinking Furnace of the Great Convention",
        "prose": (
            "Thirty paces ahead, the floor of Otheym's ruined street continues to sag with a sickening volcanic groan. "
            "Atomic fuel from the Stone Burner is melting straight down through Arrakis's sandstone shelf, venting columns of vitrified steam and bitter sulfur. "
            "Hayt stands beside you at the crater lip, his metallic eyes measuring the rate of subsidence while com-officers shout frantic readings. "
            "If the charge was loaded heavy enough to breach the planetary mantle, Dune itself will crack apart like a dried gourd."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Order Hayt to calculate the burner's fuel mass from the tremor interval and announce the crust's survival margin aloud.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's silver pupils dilate as he times three seismic pulses against the slag glare. He reports calmly that the fuel is light—meant to blind and kill here, never to split the planet.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "A fresh collapse swallows half an adobe wall and drowns Hayt's first estimate in choking dust. Stilgar snaps that a ghola's arithmetic means nothing if the earth opens under their boots.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "Hayt delivers the reassuring tonnage with flawless precision, yet adds in a low whisper only you hear: whoever tuned the yield knew your exact distance from Otheym's door.",
                        "next": "b2_a04_e13",
                    },
                ],
            },
            {
                "text": "Declare the detonation a violation of the Great Convention's atomic ban and summon Landsraad observers to inspect the glass.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar nods grimly at the political stroke: forcing the Great Houses to examine scorched basalt puts the conspiracy on the defensive before rumors can paint this blast as Fremen heresy.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "Hayt warns softly that Landsraad proctors will debate legal hair-splitting over industrial mining charges while your enemies laugh behind orbital screens, turning your wound into a courtroom farce.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "Calling in off-world inspectors lets Guild and Tleilaxu agents measure the crater's exact radiation profile—confirming to their masters how deeply the J-rays penetrated your skull.",
                        "next": "b2_a04_e11",
                    },
                ],
            },
            {
                "text": "Command your engineers to bury the pit under desert sand immediately so Arrakis swallows the atomic scar in silence.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fremen work-crews roll heavy dune-graders up the broken avenue, spilling dry golden sand across the glowing lip until the furnace hisses and dims beneath familiar desert weight.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "Superheated glass cracks under the first sand load, flinging scalding grit across two crewmen. Stilgar yells for a wider perimeter, warning that haste turns containment into another slaughter.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "Burying the pit spares Arrakeen the sight of glowing slag, yet Hayt remarks dryly that hiding a Stone Burner only invites the Landsraad to whisper that Muad'Dib himself planted it.",
                        "next": "b2_a04_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Read the harmonic pitch of the sinking rock through your boots to deduce the burner's exact Tleilaxu-Ixian firing geometry.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Through your soles you parse the downward rumble: twin directional dampers tuned to flood the courtyard with J-rays while capping core penetration. Hayt inclines his head, confirming your deduction matches his own.",
                        "next": "b2_a04_e11",
                    },
                    {
                        "text": "The seismic echoes muddle against underground water-pipes, forcing you to burn precious mental focus while pain throbs behind your temples. Stilgar pulls you back from the crumbling rim before your knees buckle.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "Your cold technical diagnosis exposes an ugly truth: only someone inside the Qizarate logistics web could have smuggled a tuned burner beneath Otheym's cellar without tripping Imperial detectors.",
                        "next": "b2_a04_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e04",
        "title": "Tandis and the Blinded Fedaykin",
        "prose": (
            "Near a fractured date-palm trunk, your veteran guard Tandis kneels in powdered plaster, clawing uselessly at seared cheekbones. "
            "Three more Fedaykin—survivors of the Shield Wall breach and seven off-world campaigns—sit shoulder to shoulder with raw strips bound over ruined eyes. "
            "One of them recognizes your bootstep in the gravel and asks in a cracked voice whether Shai-Hulud now claims them all. "
            "Stilgar stands stiff beside you, torn between compassion for his old comrades and the merciless desert canon."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Kneel beside Tandis, lay your bare palm on his trembling shoulder, and swear that no wounded Fedaykin will be cast out.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tandis catches your sleeve with soot-blackened fingers and bows his head in fierce relief. Around the ruin, younger Fremen straighten their backs, hearing imperial mercy soften the oldest law of the dunes.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "An elder Naib's messenger mutters loudly that breaking water-law for sentiment turns Fremen into soft city-dwellers. Stilgar silences him with a glare, yet his own jaw tightens in unspoken doubt.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "Your oath comforts Tandis today, yet Hayt watches the elder guards exchanging covert hand-signs: by exempting yourself and your commando from desert law, you just handed traditionalists a dangerous grievance.",
                        "next": "b2_a04_e14",
                    },
                ],
            },
            {
                "text": "Speak the solemn Fremen rite of the blind and leave each wounded warrior free to choose the Keep or the open erg.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your voice carries the dry, unsparing dignity of Sietch Tabr. Two veterans weep silently and choose the Keep's infirmary, while Tandis clasps your forearm and whispers that you still honor the sand.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "A third blinded soldier stumbles up and demands to know whether Muad'Dib himself will walk into Shai-Hulud's jaws at sunset. The brutal question hangs unanswered in the smoky hush.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "Stilgar salutes your fidelity to custom, yet fails to notice Tandis flinch at your calm tone: the warrior realizes you offered him desert honor because you already foresaw his grief.",
                        "next": "b2_a04_e12",
                    },
                ],
            },
            {
                "text": "Order your medics to fetch Tleilaxu replacement eyes for every blinded Fedaykin while refusing them for your own skull.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tandis gasps in stunned disbelief that you would purchase off-world steel sight for common guards while keeping empty sockets yourself. Even Stilgar lowers his gaze before such stern self-denial.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "Two proud veterans spit into the ash and refuse Tleilaxu metal as unclean sorcery. They warn you fiercely that a guard wearing alien steel inside the Keep becomes a spy in his own flesh.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "Hayt turns his own metallic eyes toward the wounded men and smiles bleakly: buying Tleilaxu optics for your personal bodyguard opens a quiet back door directly into your throne room.",
                        "next": "b2_a04_e13",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Trace the dry-sand cadence of Sietch Tabr on Tandis's wrist so he senses water-brotherhood beyond physical sight.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your thumb taps the old night-march code across his pulse-point—the silent language of sandriders crossing storm-blind erg. Tandis exhales sharply, steadied by a bond older than thrones or J-rays.",
                        "next": "b2_a04_e12",
                    },
                    {
                        "text": "Tandis answers your grip, yet his tremor betrays how far twelve years of imperial garrisons have softened his desert reflexes. Stilgar watches grimly as both men grieve the vanished simplicity of the dunes.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "The silent wrist-code calms the blinded veterans, yet off-world aides watching from the thopter ramp mistake the gesture for a mystical blessing—already composing hymns about Muad'Dib's healing touch.",
                        "next": "b2_a04_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e05",
        "title": "Silver Eyes Through the Dust Cloud",
        "prose": (
            '"The Tleilaxu never sell a limb or a life without hiding a lever inside the bone." '
            "--Bronso of Ix, Analysis of History.\n\n"
            "Ash parts around a tall figure in black Atreides livery whose stride carries the ghost of Caladan's training yard. "
            "Hayt—the Mentat-ghola grown from Duncan Idaho's dead cells—halts two paces before you, his faceted Tleilaxu metal eyes completely unharmed by the J-ray storm. "
            "He studies your unseeing face with clinical stillness, noticing how accurately your chin turns toward his breathing before a single word leaves his lips."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Describe the exact dust streak across Hayt's collar so the ghola knows blindness has not stripped you of sight.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's metallic lenses click softly in focus as he glances down at the chalk mark on his lapel. Respect replaces skepticism in his voice when he murmurs that an oracle needs no retinas.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "Hayt touches his collar and notes coolly that you placed the smudge a thumb-width high—a tiny discrepancy that makes his Mentat jaw tighten with sudden, dangerous curiosity.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "Your eerie accuracy rattles the escort behind you, while Hayt silently stores the observation for later: an Emperor who sees solely by prescient memory becomes blind the instant anything leaves the script.",
                        "next": "b2_a04_e15",
                    },
                ],
            },
            {
                "text": "Ask Hayt openly whether the masters of Bene Tleilax built his steel eyes specifically to outlast this Stone Burner.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A flash of wounded loyalty crosses Hayt's face before Zensunni calm returns. He admits his creators may have planned for J-rays, yet swears on whatever ghost of Duncan lingers that he knew nothing.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "Hayt answers with biting Mentat dryness: if he were merely a Tleilaxu blade, he would have struck while your sockets were still smoking instead of guarding your flank through falling stone.",
                        "next": "b2_a04_e15",
                    },
                    {
                        "text": "Your accusation stings him deeper than you expected, stirring buried conditioning beneath his Zensunni discipline—the very fracture Scytale intends to exploit when the hidden trigger hums.",
                        "next": "b2_a04_e13",
                    },
                ],
            },
            {
                "text": "Take Hayt's forearm briefly to test his pulse and lean on the dead swordmaster's ghost before the watching crowd.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath the black cuff, Hayt's radial artery beats slow and steady—neither guile nor bloodlust. Something ancient softens in his posture as he guides you smoothly past a jagged basalt slab.",
                        "next": "b2_a04_e15",
                    },
                    {
                        "text": "Two Fedaykin scowl openly at seeing their Mahdi accept a ghola's arm in the street. Hayt senses their hostility and eases his grip back the instant your boots reach clear flagstones.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "Your fingertips catch a sudden involuntary twitch in Hayt's wrist tendon—not treason, but the bewildered ache of Duncan Idaho's buried muscles trying to remember how to protect a boy from Caladan.",
                        "next": "b2_a04_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Peer past Hayt's gleaming Tleilaxu lenses into the branching nexus where his buried Duncan memory threatens to shatter.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "In the inner vision you see twin futures flickering inside his metal gaze—a murderer's blade and a reborn friend's tears. You speak one gentle Caladan phrase that anchors the truer path.",
                        "next": "b2_a04_e13",
                    },
                    {
                        "text": "Looking directly into a Tleilaxu-designed paradox floods your inner sight with jagged static. You stagger half a pace before righting yourself, warned that Hayt remains a live snare.",
                        "next": "b2_a04_e15",
                    },
                    {
                        "text": "The nexus confirms Hayt can break his masters' chains only under unbearable grief—meaning the price of waking Duncan Idaho will be paid in blood far closer to your heart than your eyes.",
                        "next": "b2_a04_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e06",
        "title": "Bijaz Singing in the Rubble",
        "prose": (
            "Pinned beside a shattered cedar doorpost, the dwarf Bijaz sits cross-legged on unbroken flagstones as though the Stone Burner bowed politely around him. "
            "Not a single hair on his oversized head is singed; his bright eyes dart across your charred sockets while his tongue trills an odd, singsong Tleilaxu couplet. "
            "Two Fedaykin haul him upright by his embroidered tunic, blades itching at their belts, while Otheym's dying gift smiles up at you like a toy wired with venom."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order Bijaz gagged and bound in an isolated transport pod immediately so his humming cannot reach Hayt's ears.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Guards clamp a leather silence-strap across the dwarf's grin before his melody finishes its third bar. Hayt blinks sharply as though waking from a brief haze, silently thanking your speed.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "Bijaz wriggles loose for half a breath and chirps a shrill, mocking rhyme about blind kings before the strap fastens. Several Fedaykin flinch at the uncanny resonance of his pitch.",
                        "next": "b2_a04_e15",
                    },
                    {
                        "text": "Muzzling the dwarf protects Hayt in the alley, yet Bijaz's dancing eyes show no alarm—confirming his Tleilaxu masters designed him to reach your palace vault alive, gag and all.",
                        "next": "b2_a04_e16",
                    },
                ],
            },
            {
                "text": "Let Bijaz finish his riddle in the open dust and listen for the hidden names Otheym encoded inside his memory.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath absurd rhymes of glass eyes and water-thieves, Bijaz slips three genuine names of Qizarate traitors from Otheym's deathbed list—a ragged ledger no torture rack could have pried cleanly.",
                        "next": "b2_a04_e15",
                    },
                    {
                        "text": "The dwarf twists your patience into theater, taunting the blinded guards until a furious Fedaykin strikes him across the lip. Stilgar drags the prisoner away before a riot breaks out.",
                        "next": "b2_a04_e16",
                    },
                    {
                        "text": "While your mind parses Otheym's list of traitors, you miss the sub-vocal whistle Bijaz threads between syllables—a planted priming key that makes Hayt's jaw lock rigid ten paces behind you.",
                        "next": "b2_a04_e14",
                    },
                ],
            },
            {
                "text": "Leave Bijaz unharmed under Hayt's direct custody so the Mentat-ghola can study a fellow Tleilaxu creation up close.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt grips the dwarf's shoulder with steady steel-eyed poise, matching Bijaz's playful sneer with cool Zensunni irony. Watching one Tleilaxu tool fence with another already yields subtle tells.",
                        "next": "b2_a04_e16",
                    },
                    {
                        "text": "Stilgar protests sharply that handing a captive serpent to a ghola invites double treason. You hold firm, though the rift between your Fremen Naib and Duncan's shadow widens visibly.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "As Hayt marches Bijaz toward the waiting thopter, the dwarf murmurs three soft words against the ghola's cuff—leaving a quiet shiver along Hayt's spine neither guard nearby detects.",
                        "next": "b2_a04_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop your pitch into the cold Bene Gesserit command register and strip the playful cadence straight off Bijaz's tongue.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your blind command hits like iron dropped into still water. Bijaz's mocking grin snaps off; trembling despite Tleilaxu conditioning, he spits out the raw truth that Scytale wore Lichna's face into this house.",
                        "next": "b2_a04_e14",
                    },
                    {
                        "text": "Tleilaxu mental baffles resist the Voice's full compulsion, twisting Bijaz's confession into a choking laugh. Still, the momentary crack lets you hear the Face Dancer's lingering rhythm in his phrasing.",
                        "next": "b2_a04_e16",
                    },
                    {
                        "text": "The compulsion works almost too cleanly—Bijaz falls limp in the guards' hands, yet the startled silence among your Fedaykin reminds you how terrifying an eyeless Emperor sounds when wielding witch-power.",
                        "next": "b2_a04_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e07",
        "title": "First Step on the Locked Vision",
        "prose": (
            "Rescue ornithopters drop through the ochre haze, their articulated wings whipping curtains of cinder across the Old Gap's broken roofs. "
            "Between you and the boarding ramp lies twenty yards of shattered timber, tangled copper wire, and cracked pottery shards. "
            "Stilgar stretches out an elbow to steady your walk, his palm hovering inches from your cloak while dozens of Fremen veterans watch in taut silence. "
            "Every pebble ahead shines inside your memory with lethal clarity—if you dare surrender completely to the track."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Wave Stilgar's arm away and walk straight up the thopter ramp without brushing a single splinter of fallen wood.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your boots clear a jagged clay shard, pivot over a sagging beam, and strike the steel ramp dead center. Fedaykin drop their eyes in awe—sure now that Muad'Dib still sees beyond mortal flesh.",
                        "next": "b2_a04_e15",
                    },
                    {
                        "text": "A stray gust shifts a loose wire half a finger-width across your instep, drawing a sharp metallic scrape before you recover. Only Hayt catches the microscopic hesitation in your stride.",
                        "next": "b2_a04_e16",
                    },
                    {
                        "text": "Walking unaided buys you the throne for another season, yet the cold click of prescience locking over your will tells you that every free choice just shrank toward a single rail.",
                        "next": "b2_a04_e09",
                    },
                ],
            },
            {
                "text": "Accept Stilgar's guiding grip across the debris so your Fremen Naib sees a wounded comrade rather than a cold god.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's calloused hand closes firmly around your forearm, warming with fierce, familiar devotion. For ten paces through the ash you are Usul and his Naib again, bound by desert trust.",
                        "next": "b2_a04_e16",
                    },
                    {
                        "text": "Watching the Emperor lean on another man's arm triggers uneasy whispers along the perimeter guard. By nightfall, Qizarate spies will report to the Temple that Muad'Dib walks truly helpless.",
                        "next": "b2_a04_e09",
                    },
                    {
                        "text": "Stilgar guides you faithfully up the ramp, yet you feel the tremor in his thumb: if his friend really is blind, the sacred law of the deep erg is already sharpening its knife.",
                        "next": "b2_a04_e15",
                    },
                ],
            },
            {
                "text": "Pace forward beside Hayt and ask him aloud to call out every obstacle while you silently compare his words to memory.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's measured cadence names every joist and puddle while your inner map verifies each inch—catching where the blast deviated by fractions from the old timeline. Together you board with calm discipline.",
                        "next": "b2_a04_e09",
                    },
                    {
                        "text": "Relying on the ghola's metallic eyes in front of Fremen veterans stings Stilgar's pride. He falls three paces behind, jaw rigid as he watches off-world steel replace desert brotherhood.",
                        "next": "b2_a04_e15",
                    },
                    {
                        "text": "Hayt omits one cracked tile deliberately as a silent test; when your boot arcs cleanly over it anyway, his intake of breath confirms he now suspects the secret of your vision.",
                        "next": "b2_a04_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e08",
        "title": "Prop-Wash on the Keep Roof",
        "prose": (
            "The ornithopter settles onto the obsidian landing apron crowning your colossal Keep while afternoon heat rises off Arrakeen's endless roofs. "
            "Before the wing-vanes finish folding, Chani breaks through the cordon of royal guards, her stillsuit hood thrown back and desert sand clinging to her cheeks. "
            "She halts three paces from the ramp, breathing fast as she smells roasted optic flesh beneath the dry linen strip across your eyes. "
            "Behind her, Suk medics wait with chrome stretchers and lowered gazes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Step down alone, catch Chani's outstretched hand without fumbling, and whisper her sietch pet-name beneath the rotor whine.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fingers find hers on the first reach and draw her knuckles against your lips. Tears sting Chani's desert-trained restraint as she anchors her shoulder to yours and glares the medics back.",
                        "next": "b2_a04_e16",
                    },
                    {
                        "text": "Chani grips your wrist tightly, yet her thumb brushes the dry ash under your bandage and turns cold with fury. She demands on the spot whose head will answer for the Old Gap.",
                        "next": "b2_a04_e09",
                    },
                    {
                        "text": "Your unerring reach for her hand comforts her for one heartbeat before a chill crosses her face—she realizes you knew the exact millimeter where she would stand before the thopter touched stone.",
                        "next": "b2_a04_e10",
                    },
                ],
            },
            {
                "text": "Wave the Suk stretcher aside and order Stilgar to summon the High Council before the blood dries on your tunic.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The landing pad stiffens into imperial precision as heralds sprint for the elevator shafts. Stilgar echoes your command with booming authority, crushing panic before rumors can fracture Arrakeen's garrisons.",
                        "next": "b2_a04_e09",
                    },
                    {
                        "text": "Chani plants herself squarely in front of the basalt arch, refusing to yield an inch until the Suk doctor cleans the radiation burns. Even Stilgar bows his head and sides with her.",
                        "next": "b2_a04_e10",
                    },
                    {
                        "text": "By turning straight to statecraft on the tarmac, you spare yourself Chani's searching questions—yet Stilgar notices how swiftly the Emperor swallowed Usul the instant pain struck.",
                        "next": "b2_a04_e16",
                    },
                ],
            },
            {
                "text": "Walk directly into the Keep's shadowy lift bay with Chani at your flank, refusing both escort rails and court spectacle.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stride hits the threshold groove cleanly as the heavy bronze doors slide shut behind you and Chani. Alone in the descending stillness, she exhales sharply and rests her brow against your chest.",
                        "next": "b2_a04_e10",
                    },
                    {
                        "text": "Leaving the rooftop without a word to the assembled Qizarate envoys feeds dark speculation across the balconies. Stilgar lingers outside to bark down priests already whispering of divine wrath.",
                        "next": "b2_a04_e16",
                    },
                    {
                        "text": "In the quiet lift shaft, Chani notices you press the infirmary rune without grazing the metal frame—and realizes with quiet dread that your blindness has changed the very air between you.",
                        "next": "b2_a04_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e09",
        "title": "The Velvet Tray of Bene Tleilax",
        "prose": (
            '"Accept a gift from Bene Tleilax and you invite their fingers behind your eyelids forever." '
            "--The Tleilaxu Compendium of Flesh and Steel, Restricted Imperial Copy.\n\n"
            "Cold antiseptic vapor stings your nostrils inside the Keep's basalt infirmary. "
            "A diamond-marked Suk physician clears his throat beside an open lacquered box holding two faceted steel spheres coiled with golden nerve-leads—Tleilaxu metal eyes, couriered from Arrakeen's embassy within an hour of the blast. "
            "Through the doorway waits the Tleilaxu factor's clerk while Hayt watches silently from the shadows, his own metallic lenses catching the surgical lamps."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Snap the velvet lid shut and command the Suk doctor to return the Tleilaxu metal eyes unopened to their embassy.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The brass clasp clicks shut with finality. Outside the doorway, the Tleilaxu clerk hides a sharp flicker of frustration, while Hayt inclines his head in quiet approval of your refusal to wear borrowed steel.",
                        "next": "b2_a04_e17",
                    },
                    {
                        "text": "The Suk physician protests in genuine distress that empty sockets risk cranial infection and political collapse. You silence him coldly, leaving the infirmary thick with unspoken fear of an eyeless sovereign.",
                        "next": "b2_a04_e18",
                    },
                    {
                        "text": "Rejecting the prosthetic spheres denies the Tleilaxu a surgical leash, yet the clerk bows smoothly and withdraws—sure now that your refusal hides an even rarer weakness worth studying.",
                        "next": "b2_a04_e19",
                    },
                ],
            },
            {
                "text": "Order your Suk medic to seal the charred sockets cleanly with desert salve and ban every prosthetic merchant from the Keep.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Cool creosote-scented unguent soothes the raw bone rims as Fremen guards escort the Tleilaxu factor's man down the basalt corridor. Word spreads through the barracks that Muad'Dib rejected unclean off-world artifice.",
                        "next": "b2_a04_e18",
                    },
                    {
                        "text": "Banning the Tleilaxu envoys draws bitter complaints from Guild trade monitors who whisper that the Emperor's fanatical pride now threatens delicate Imperial treaties over a simple surgical graft.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "The desert salve numbs the burns, yet Hayt remarks softly from the wall that driving Tleilaxu factors out the front gate only pushes their Face Dancers deeper into your kitchen corridors.",
                        "next": "b2_a04_e17",
                    },
                ],
            },
            {
                "text": "Have Hayt dismantle one metal sphere on the surgical tray to expose whatever hidden compulsion circuitry the Tleilaxu wired inside.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With scalpel-steady fingers Hayt cracks the alloy casing and reveals a microscopic frequency resonator coiled around the optic bridge—irrefutable proof the gift was meant to enslave your cortex.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "The optical core yields only spotless micro-crystal and sterile neural thread, leaving the Tleilaxu clerk smiling innocently at your paranoia while the Suk physician grimaces over ruined masterwork.",
                        "next": "b2_a04_e17",
                    },
                    {
                        "text": "Even as Hayt probes the shattered sphere, you catch the stillness in his shoulders: examining the very craft mounted inside his own skull reminds him painfully that he too is Tleilaxu property.",
                        "next": "b2_a04_e18",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the dark timeline where steel lenses take root in your skull and name the Tleilaxu price aloud.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You speak in chilling detail of the contract hidden behind their mercy—an Emperor bound by optical tribute until he begs for flesh tanks. The Tleilaxu clerk pales and retreats without another syllable.",
                        "next": "b2_a04_e17",
                    },
                    {
                        "text": "Peering down the metallic-eyed branch drags nausea through your gut as phantom steel clicks inside your own head. You dismiss the room abruptly before the clerk sees your hand tremble.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "Your prophecy exposes their trap cleanly, yet Hayt catches the bleak note beneath your triumph: refusing Tleilaxu steel leaves you shackled instead to the even harsher tyrant of your own vision.",
                        "next": "b2_a04_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e10",
        "title": "Hayt's Mirror of Steel Sight",
        "prose": (
            "Once the physicians depart, silence settles over the chilled stone chamber like fine dust in a sealed tomb. "
            "Hayt remains near the tall slit window, his metallic Tleilaxu eyes gleaming faintly against the orange twilight falling over Arrakeen's canal towers. "
            "He taps one knuckle lightly beside his own steel socket and speaks in the dry cadence of a Zensunni koan: "
            "to wear dead metal is servitude, yet to see only by memory of a vision already dreamt may prove a tighter prison still."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Challenge Hayt to explain why he feels pity for an Emperor when he himself bears Tleilaxu steel in both sockets.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt answers without flinching: because his metal eyes show him the present moment's surprises, whereas your locked vision condemns you to relive a tragedy already chiselled in stone.",
                        "next": "b2_a04_e18",
                    },
                    {
                        "text": "A sharp spark of resentment flashes across the ghola's disciplined face. He reminds you coolly that he never chose the axolotl tank, whereas you chose the throne that drew the burner.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "Beneath his crisp Zensunni parry, you hear a faint tremor of Duncan Idaho's old fierce loyalty—a spark the Tleilaxu thought they had drowned beneath Mentat logic.",
                        "next": "b2_a04_e20",
                    },
                ],
            },
            {
                "text": "Admit quietly that prescient sight feels like walking a narrow glass bridge over abyssal darkness, one step from falling.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your rare candor lowers Hayt's guard by a fraction. He steps closer and speaks softly of Zensunni stillness—teaching that even on a narrow bridge, a warrior still chooses how he faces the wind.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "Hayt's Mentat reflexes seize instantly on your confession, cataloging the vulnerability with clinical precision that feels painfully alien to the laughing swordmaster who once taught you on Caladan.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "Confessing weakness to a Tleilaxu construct risks handing Scytale's network a vital clue—yet the sudden ache in Hayt's breathing tells you he intends to guard that secret with his life.",
                        "next": "b2_a04_e18",
                    },
                ],
            },
            {
                "text": "Remind Hayt sternly that Duncan Idaho obeyed orders without lecturing his Duke, and send him to inspect the perimeter guards.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt clicks his heels in crisp Atreides salute, swallowing his philosophy behind formal obedience. He leaves immediately to tighten the outer bastion watches against fresh infiltrators.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "Invoking his dead original stiffens Hayt's shoulders like a lash. Before exiting, he reminds you quietly that ghosts make poor counselors and obedient steel never warns a master of his own blind spot.",
                        "next": "b2_a04_e18",
                    },
                    {
                        "text": "Pushing him back into strict military distance steadies your command today, yet leaves Hayt alone in the corridor where Bijaz's whispered conditioning waits to work unchallenged.",
                        "next": "b2_a04_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Shift into a fluid Caladan guard stance without warning and let your body ask whether Duncan's reflexes still live inside Hayt.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Before conscious thought intervenes, Hayt mirrors your old feint with identical left-foot pivot and raised parry—freezing in shock as dead Duncan's muscle-memory surfaces through Tleilaxu flesh.",
                        "next": "b2_a04_e18",
                    },
                    {
                        "text": "Your blind feint clips a brass instrument stand with a sharp clang, and Hayt catches your wrist cleanly in Mentat calculation rather than remembered warmth, reminding you how far away Duncan remains.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "Hayt's involuntary counter-stance proves the buried soul can wake, yet the startled terror in his steel lenses shows he suddenly fears what Tleilaxu compulsion may awaken beside it.",
                        "next": "b2_a04_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e11",
        "title": "Chani's Hands on the Charred Bandage",
        "prose": (
            "Late night wind hums against the Keep's high moisture-vanes as Chani enters your darkened alcove without knocking. "
            "She carries a bowl of warm spice-infused water and clean linen strips from Sietch Tabr, shunning every imperial droid. "
            "When she lifts the scorched gauze from your brow, her breath catches at the twin darkened hollows staring calmly past her shoulder. "
            "Her fingers brush your cheekbone as she asks in a fierce whisper why you refused the surgeon's steel eyes."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Tell Chani plainly that Tleilaxu metal eyes carry a leash, and you will never let enemies buy a piece of Usul.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Fierce desert pride warms Chani's voice as she washes the ash gently from your temples. She kisses your scarred brow and swears she would rather guide a free blind man than share a cage.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "Chani presses the warm cloth harder against your forehead, warning angrily that dead pride will not shield you when Fremen Naibs cite ancient law to march you into the dunes.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "She accepts your distrust of Tleilaxu steel, yet freezes when you name the exact silver thread hanging loose from her cuff—realizing you are watching her through something far colder than flesh.",
                        "next": "b2_a04_e21",
                    },
                ],
            },
            {
                "text": "Hold her waist close and promise softly that while your vision holds, you still see every freckle on her face clearly.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani buries her face against your collarbone, her shoulders shaking with silent desert grief before steadying. For a fragile hour inside the darkened room, throne and conspiracy recede beneath old love.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "Chani pulls back a span and searches your empty sockets sharply: she asks what happens on the terrible morning when your vision slips by even one heartbeat and leaves you truly lost.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "Your gentle promise calms her pulse, yet your own heart turns cold as you feel the silent calendar ticking behind your brow—knowing how few breaths remain before the birth-chamber.",
                        "next": "b2_a04_e19",
                    },
                ],
            },
            {
                "text": "Ask Chani to summon Stilgar and prepare the desert stillsuits, reminding her that Fremen law makes no exception for Emperors.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani's fingers stop trembling and grow steel-firm on the basin rim. She whispers that if the deep erg calls you home, she will walk beside your blind step until the last dune takes you both.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "Blazing fury flashes in Chani's voice as she knocks the brass bowl clattering across the stone table. She swears she did not endure twelve years of palace venom merely to surrender you to sandworms.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "Mentioning the stillsuits awakens Chani's deepest instinct for Sietch Tabr—planting the seed of her resolve to flee Arrakeen's poison and bear your child back under real desert rock.",
                        "next": "b2_a04_e20",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Breathe the cinnamon-bitter steam from her Tabr basin and anchor your shared silence in the old Cave of Ridges vow.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The scent of sietch sage and recycled rock-dew strips away the marble Keep around you both. Chani exhales in quiet harmony, binding the fresh linen with steady, unhurried desert grace.",
                        "next": "b2_a04_e19",
                    },
                    {
                        "text": "Even the familiar scent of Sietch Tabr cannot wash away the ozone tang burned into your brow. Chani finishes the knot with tight lips, painfully aware that Arrakeen's air has already changed you both.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "Sharing that water-bond eases Chani's grief, yet Stilgar waiting outside the curtain overhears your murmured desert vow and guesses that Muad'Dib is already preparing his final walk into the bled.",
                        "next": "b2_a04_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e12",
        "title": "Stilgar and the Law of the Blind",
        "prose": (
            '"The blind man gives his water to Shai-Hulud; only thus does the tribe survive the dry season." '
            "--Sayings of the Desert Naibs, Sietch Tabr Oral Record.\n\n"
            "Stilgar stands rigidly before the carved quartz map-table, knuckles white against the polished edge. "
            "He has served you from the Cave of Ridges through sixty-one billion dead, yet tonight his jaw trembles beneath an impossible duty. "
            "Three southern Naibs have sent quiet couriers citing the ancient Fremen canon: a blind man cannot lead the ichwan bedwine, and custom commands him to walk alone into the open desert."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Face Stilgar squarely and tell him you will honor the desert law the exact instant your inner sight truly fails you.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief breaks across Stilgar's weathered face like rain on cracked clay. He bows his head over his crysknife hilt and vows to hold the southern Naibs in check as long as Muad'Dib truly sees.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "Stilgar straightens stiffly, reminding you that desert law asks for living eyes, not mystical excuses. He obeys your seal today, yet warns grimly that older tribesmen will test your claim in council.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "Your solemn pledge satisfies Stilgar's conscience, yet ties an unseen noose around your future: the moment prescience fractures, your own word will hand Stilgar the duty of watching you walk away.",
                        "next": "b2_a04_e22",
                    },
                ],
            },
            {
                "text": "Remind Stilgar that the Fremen are no longer hunted nomads clinging to scarcity, and imperial law now supersedes sietch custom.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar swallows hard and bends his knee with heavy bureaucratic compliance—the fierce Naib of Sietch Tabr shrinking another inch into an obedient imperial minister before your empty sockets.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "A flash of the old desert lion leaps in Stilgar's eyes. He slams his fist on the quartz map and snarls that abandoning the desert's law destroys the very soul that conquered the Imperium.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "Overriding tribal law keeps your throne unchallenged for now, yet Chani listening from the side alcove bows her head in quiet sorrow—hearing Usul speak with Shaddam Corrino's cold tongue.",
                        "next": "b2_a04_e20",
                    },
                ],
            },
            {
                "text": "Invite Stilgar to challenge you under Tahaddi al-Burhan right here if he believes a blind Naib weakens the tribe.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar recoils as though struck, his hand dropping far clear of his crysknife. He swears hoarsely that he would sever his own wrist before raising steel against Usul, silencing his doubts in shame.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "Stilgar's shoulders heave with wounded anger: he calls your challenge cruel manipulation, knowing his own sacred oath forbids him to draw on you while leaving the southern Naibs unanswered.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "Forcing Stilgar to back down displays raw dominance, yet you hear the hollow crack beneath his loyalty—a proud desert chieftain realizing his friend now rules him through guilt rather than brotherhood.",
                        "next": "b2_a04_e21",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Recite the forgotten pre-Jihad clause of the blind oracle—who stays only while he warns the troop of every hidden worm.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Stilgar blinks in stunned recognition of the archaic deep-erg verse taught only to elder Sayyadina. You have answered desert law with older desert law, binding him back to your side with clean honor.",
                        "next": "b2_a04_e20",
                    },
                    {
                        "text": "Stilgar nods reluctantly at the ancient verse, yet mutters that the old tribes expected a blind seer to sit humbly beside the water-urn—not command legions across ten thousand conquered worlds.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "Invoking the forgotten clause buys priceless months with the Naibs, while Chani watches your serene face with uneasy awe—wondering how much longer your oracle can outrun Shai-Hulud's summons.",
                        "next": "b2_a04_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e13",
        "title": "Naming the Thread on Stilgar's Sleeve",
        "prose": (
            "Outside the arched basalt threshold, anxious aides and provincial Naibs crowd the polished gallery, craning for a glimpse of the burned Emperor. "
            "Stilgar clears his throat nervously beside a newly arrived courier from the southern shield garrisons. "
            "Before anyone announces the visitors, you turn your scarred sockets smoothly toward the doorway: "
            "you can recall every fold of green dye on Stilgar's jubba, the salt ring on the courier's boot, and the exact tremor in the scribe's ink-stained wrist."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_alia",
        "options": [
            {
                "text": "Name the courier's frayed green cuff, the crooked hawk pin on his cloak, and the dispatch seal hidden in his belt.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The courier drops to one knee with a strangled gasp as Stilgar's jaw slackens in superstitious awe. Within an hour, every wing of the Keep whispers that blindness merely sharpened Muad'Dib's terrible sight.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "Your precise recital silences the gallery, yet Stilgar steps back half a pace in chilled unease—staring at your blackened lids as though a stranger wore the face of his old comrade.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "Alia watching from the upper colonnade shivers silently: dazzling the court with photographic prophecy turns your courtiers into fearful statues while tightening the invisible iron cage around your every step.",
                        "next": "b2_a04_e23",
                    },
                ],
            },
            {
                "text": "Greet the visitors by voice and scent alone, letting them believe simple desert training guides your awareness.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You identify the courier by the alkaline musk of southern erg dust on his cloak and Stilgar by the creak of oiled boot-leather. The modest competence calms the veterans without feeding priest-hysteria.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "Two skeptical Naibs exchange dark glances, unconvinced that nose and ear can guard an Imperium against Face Dancers. Stilgar hurries the delegation away before open whispers of desert exile begin.",
                        "next": "b2_a04_e23",
                    },
                    {
                        "text": "Concealing your locked vision spares the court a religious panic today, yet leaves Qizarate plotters emboldened to believe their Stone Burner finally crippled the Emperor's vigilance.",
                        "next": "b2_a04_e21",
                    },
                ],
            },
            {
                "text": "Stride straight past Stilgar into the crowded gallery without slowing, forcing every courtier to yield the centerline.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ministers and guards part like dry reeds before your unerring stride. You halt an exact inch short of the marble balustrade, leaving the gallery breathless at imperial sovereignty unbroken by fire.",
                        "next": "b2_a04_e23",
                    },
                    {
                        "text": "A startled clerk drops his ridulian scroll directly across your path; your quick Weirding side-step clears the cylinder, yet the abrupt twitch betrays how precariously your stride rides the vision.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "Stilgar hurries after you with tightened lips, while Alia notes from above that commanding fear through blind perfection makes men obey—and makes desperate men plot sharper knives.",
                        "next": "b2_a04_e22",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Speak the exact words forming on the courier's tongue half a second before his lips part to deliver them.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The courier's mouth hangs open around the unspoken garrison code you just recited verbatim. Absolute, trembling silence claims the basalt hall as Stilgar murmurs the old protective prayer against jinn.",
                        "next": "b2_a04_e21",
                    },
                    {
                        "text": "Halfway through the sentence your oracle flickers over an altered digit, causing you to snap silent sharply. The courier stammers through his report, shaken yet dimly aware the god slipped.",
                        "next": "b2_a04_e23",
                    },
                    {
                        "text": "Alia grips the cold stone rail overhead with white knuckles: every time you perform temporal theater for frightened ministers, you weld another bar onto the prison keeping you from choosing any alternate tomorrow.",
                        "next": "b2_a04_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e14",
        "title": "Alia's Shudder in the Darkened Corridor",
        "prose": (
            "In the echoing cloister bridging the Keep to her towering Temple, St. Alia of the Knife steps out from a column's shadow and halts directly across your track. "
            "At fifteen she smells of spice-incense, ozone, and restless adolescent sweat—yet her pre-born gaze cuts deeper than any Reverend Mother's. "
            "She does not weep for your scorched sockets; instead she shudders at the brittle, metallic tautness vibrating off your skull, asking softly whether her brother is still alive inside the oracle."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_chani",
        "options": [
            {
                "text": "Take Alia's cold hands and warn her gently never to drown her own mind in spice seeking the same locked vision.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia's fierce priestess mask cracks into a terrified younger sister's warmth. She squeezes your palms hard, promising to guard her boundaries against the swarming ancestral voices pressing at her temples.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "Alia jerks her wrists free with bitter defiance, accusing you of hoarding the only sight that could help her steer the Regency if the conspiracy takes your life tomorrow.",
                        "next": "b2_a04_e23",
                    },
                    {
                        "text": "Your warning lands true for a heartbeat, yet beneath her obedient nod you hear the faint, greedy chuckle of an old ancestral shade already waiting for her next spice trance.",
                        "next": "b2_a04_e24",
                    },
                ],
            },
            {
                "text": "Ask Alia what shapes her own prescient intuition perceives around the Tleilaxu plot where Edric's tank blinds your gaze.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia narrows her spice-blue eyes and shares what her fractured flashes caught: a gilded tank, a silver-eyed blade, and a woman's hand pouring bitter powder into Chani's cup.",
                        "next": "b2_a04_e23",
                    },
                    {
                        "text": "Alia laughs harshly, reminding you that two oracles peering through the same Guild-clouded storm only blind each other further—and that your own rigid timeline leaves her suffocating in shadow.",
                        "next": "b2_a04_e24",
                    },
                    {
                        "text": "Inviting your pre-born sister to match visions feeds her hunger for heavier melange doses—nudging her one dangerous stride closer to the very overdose that cracks open her inner defenses.",
                        "next": "b2_a04_e22",
                    },
                ],
            },
            {
                "text": "Tell Alia firmly that the Empire requires a cold, unwavering Regency from her Temple rather than sisterly dread in the shadows.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Alia lifts her chin and drapes her golden robes back into hieratic poise. She vows coldly that the Temple will crush Korba's whisperers before another traitor breathes near the Keep.",
                        "next": "b2_a04_e24",
                    },
                    {
                        "text": "Your stern dismissal wounds her deeper than a slap. Alia steps aside into the pillar's gloom, muttering that an Emperor made of clockwork remembers every second except how to love his blood.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "Hardening Alia into an iron regent stabilizes the Temple guards today, yet Chani later warns you quietly that loneliness inside an ancient mind breeds far darker monsters than rebellion.",
                        "next": "b2_a04_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Open a brief, guarded resonance with Alia's pre-born chorus to steady the swirling voices behind her eyes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "For three timeless heartbeats your disciplined Atreides will lends Alia an anchor against the clamoring dead. Tears slip down her cheeks as calm returns to her breathing and gratitude softens her jaw.",
                        "next": "b2_a04_e22",
                    },
                    {
                        "text": "As your inner corridors brush hers, an oily, triumphant bass laugh—echoing from Giedi Prime's dead bloodline—slams against your barrier, forcing you to sever contact before both minds splinter.",
                        "next": "b2_a04_e24",
                    },
                    {
                        "text": "The shared resonance calms Alia tonight, yet leaves a cold chill along your spine: you just sensed how thin the wall inside her temple has already worn against Abomination.",
                        "next": "b2_a04_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e15",
        "title": "Qizarate Miracles and the Smell of Ozone",
        "prose": (
            "From the sun-bleached plaza below your balcony rises the bronze roar of Qizarate hymn-horns. "
            "Korba the Panegyrist's sub-priests are already proclaiming that divine lightning burned away Muad'Dib's earthly eyes so he might gaze unhindered upon paradise. "
            "Down by the palace fountain, scarred Fremen veterans who bled at Arrakeen's breach glare up at the chanting pilgrims in stony disgust, while Stilgar asks whether to break the sermon with clubs or let the theater burn itself out."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Voice",
        "npc": "char_stilgar",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Step onto the stone parapet unmasked and denounce the miracle-mongers as liars trading on Fremen blood.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your amplified voice rolls dry and bitter across the plaza, stripping away Korba's incense fairy-tale. Old Fedaykin hammer their fists over their hearts while off-world pilgrims fall into stunned hush.",
                        "next": "b2_a04_e23",
                    },
                    {
                        "text": "Fanatical acolytes twist your very denunciation into ecstatic proof of divine humility, shouting louder than before until Stilgar's guards drag two brawling veterans off the steps.",
                        "next": "b2_a04_e24",
                    },
                    {
                        "text": "Irulan notes calmly from the shaded colonnade how every attempt to smash your own myth only polishes another facet of it—leaving Korba freer to plot behind theatrical tears.",
                        "next": "b2_a04_e17",
                    },
                ],
            },
            {
                "text": "Let Korba's priests spin their miracle undisturbed while Stilgar quietly traces which acolytes funded the plaza banners.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar dispatches plain-clothed scouts into the chanting press; by sunset they map the exact gold channels linking Korba's loudest heralds to Otheym's vanished neighborhood.",
                        "next": "b2_a04_e24",
                    },
                    {
                        "text": "Allowing the Qizarate carnival to swell infuriates the desert veterans lining the barracks gate. Several Fedaykin captains ask Stilgar darkly whether Muad'Dib now prefers chanting eunuchs to crysknives.",
                        "next": "b2_a04_e17",
                    },
                    {
                        "text": "Your cold patience yields sharp evidence against Korba, yet Irulan records in her cipher journal how effortlessly the priesthood now shapes imperial truth whenever the Emperor stays silent.",
                        "next": "b2_a04_e23",
                    },
                ],
            },
            {
                "text": "Order the plaza cleared of both priests and brawlers and proclaim three days of dry desert silence for the blinded dead.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Imperial drums beat the stark water-mourning cadence of Sietch Tabr. Pilgrims scatter in sober fear while veteran Fremen bow their heads, grateful to hear grief honored without priestly gilding.",
                        "next": "b2_a04_e17",
                    },
                    {
                        "text": "Qizarate wardens protest smoothly that silencing prayer invites heresy across three hundred worlds, forcing Stilgar to station double watches around the Temple gates through the night.",
                        "next": "b2_a04_e23",
                    },
                    {
                        "text": "Clearing the square cools immediate bloodshed, yet the enforced hush across Arrakeen leaves every tavern whispering one dangerous question: how long can a blind monarch silence an empire?",
                        "next": "b2_a04_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e16",
        "title": "The Tleilaxu Envoy's Courteous Lament",
        "prose": (
            "Sweet jasmine musk and damp off-world silk announce the Tleilaxu trade legate inside the small audience room. "
            "Bowing with boneless courtesy, the slight, pale-skinned emissary expresses profound grief that His Majesty declined Bene Tleilax's surgical gift of metal eyes. "
            "Behind his polite sympathy you hear every calculating micro-pause: the legate is watching whether your head tracks his shifting boots, hunting the exact mechanism by which an eyeless sovereign still rules."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Hold your scarred face frozen toward the empty chair while naming every silent step the legate takes across the carpet.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The legate freezes mid-glide on the woven spice-rug, his perfumed poise fracturing for one priceless heartbeat. He retreats swiftly, carrying word to his masters that blinding Muad'Dib failed utterly.",
                        "next": "b2_a04_e24",
                    },
                    {
                        "text": "The emissary applauds with silken irony and quietly notes how rigidly your shoulders stay aligned to a single axis—deducing far more about prescient lock than you wished to show.",
                        "next": "b2_a04_e17",
                    },
                    {
                        "text": "Hayt standing behind the screen confirms your suspicion afterward: the legate never cared about selling steel eyes; he came solely to measure whether the Stone Burner rattled your oracle.",
                        "next": "b2_a04_e18",
                    },
                ],
            },
            {
                "text": "Offer a barbed counter-bargain—hinting you might reconsider Tleilaxu wares if their masters surrender the smuggler who supplied the burner.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cool mercantile trap forces the legate onto shifting ground; in his haste to disclaim any atomic traffic, he slips an obscure Ixian transit code Hayt immediately commits to memory.",
                        "next": "b2_a04_e17",
                    },
                    {
                        "text": "The envoy smiles like a merchant scenting desperation, replying smoothly that Bene Tleilax trades in healing flesh rather than war—and whispering softly that flesh tanks can restore far more than eyes.",
                        "next": "b2_a04_e18",
                    },
                    {
                        "text": "Dangling a fake concession keeps the Tleilaxu talking, yet plants a terrifying seed in their calculations: they begin wondering what even greater loss might finally bring Muad'Dib to their table.",
                        "next": "b2_a04_e24",
                    },
                ],
            },
            {
                "text": "Terminate the audience in three cold syllables and have Hayt escort the envoy past the open display of captured Bijaz's cell.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Walking the legate past the sealed vault where Otheym's dwarf sits silenced jolts the emissary's mask into brittle pallor. Hayt returns reporting that the Tleilaxu delegation doubled its courier traffic.",
                        "next": "b2_a04_e18",
                    },
                    {
                        "text": "The abrupt expulsion triggers an immediate Guild diplomatic protest over envoy immunity, giving Edric's allies fresh pretext to slow spice-freighter schedules across three rim sectors.",
                        "next": "b2_a04_e24",
                    },
                    {
                        "text": "Showing the legate where Bijaz is caged proves your reach, yet Hayt warns softly that a Tleilaxu master never leaves a tool behind unless he wants the cage opened from within.",
                        "next": "b2_a04_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e17",
        "title": "The Council of Naibs Measures Your Footfall",
        "prose": (
            '"A Naib proves his sight not by sermons, but by where his boot falls when someone moves the coals." '
            "--From the Transcripts of the Arrakeen Majlis, Year Twelve.\n\n"
            "Twenty scarred desert Naibs sit cross-legged around the sunken basalt ring, heavy stillsuits creaking beneath ceremonial cloaks. "
            "Moments before the brass doors opened, an elder from the Red Erg nudged a glowing incense brazier three finger-widths into your walking lane. "
            "Now every eye in the chamber locks onto your boots as you advance unguided across the stone, Stilgar watching with breath held tight behind his beard."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_stilgar",
        "ally": "char_chani",
        "options": [
            {
                "text": "Halt cleanly before the shifted brazier, nudge it back with your heel, and ask the Red Erg Naib why he tests Usul.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bronze scrapes stone as your boot slides the glowing dish straight back onto its mosaic inlay. The Red Erg elder bows his forehead to his knees in hushed apology while Stilgar exhales triumphantly.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "Your sharp humiliation of a respected desert chieftain silences the ring today, yet breeds bitter pride among the southern delegations who resent being tricked like novices in front of city priests.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Every Naib leaves convinced your eyes still work by miracle, yet Chani watching from the gallery notices how your toes cleared the coals by an exact fraction—no heat-sense, only cold remembered script.",
                        "next": "b2_a09_e01",
                    },
                ],
            },
            {
                "text": "Step around the embers without remark and open the council immediately with the indictment of Korba's Qizarate traitors.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ignoring their petty trap altogether strips it of dignity. As you lay Otheym's evidence before the assembly, the Naibs' skepticism pivots swiftly into fierce desert rage against Korba's corruption.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Two traditionalists interrupt your indictment to insist that desert law regarding the blind precedes every trial of priests. Stilgar has to hammer his staff twice before order settles back over the ring.",
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": "Moving smoothly past the brazier wins the floor, yet leaves the Red Erg elder unconvinced—whispering afterward to Korba's allies that perhaps you only felt the glowing charcoal's heat on your shin.",
                        "next": "b2_a05_e01",
                    },
                ],
            },
            {
                "text": "Kick the glowing brazier flat across the floor and warn the assembly that desert law binds loyalty before superstition.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sparks fountain across the dark stone while guards snap hands to crysknives. Shocked into raw obedience by the blind Emperor's fury, the dissenting Naibs drop their gaze and swear swift fealty.",
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": "Red embers scorch the fringe of an elder's cloak, turning uneasy testing into open desert offense. Stilgar steps quickly between you and the insulted Naib before blood law can be invoked.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "Violence breaks the quiet test in a single heartbeat, yet Chani hears the hollow ring of Caladan imperial wrath drowning out the patient water-justice that once made Fremen follow Muad'Dib.",
                        "next": "b2_a05_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the shifting spice-draft off the coals and walk the perimeter blindfold-still as sandriders cross a night blow.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You glide along the stone lip without tapping a toe, naming the scent of each sietch's dry-moss incense as you pass. Reverent murmurs of old worm-rider brotherhood wash out every whisper of exile.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "Your desert poise impresses the elder hunters, yet the heat drafts in a marble palace betray a slight pause beside the third column—enough for Stilgar to grip his belt in quiet anxiety.",
                        "next": "b2_a09_e01",
                    },
                    {
                        "text": "Winning the Naibs by pure desert craft proves you do not need oracle tricks for every footstep, yet quietly deepens Chani's longing to pull you far away from this marble cage.",
                        "next": "b2_a05_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e18",
        "title": "Hayt's Unscripted Blade in the Solar",
        "prose": (
            "Morning sunlight slices diagonally across the Keep's high training solar, illuminating motes of cinnamon dust drifting above scarred wooden parquet. "
            "Without warning or bow, Hayt whips a blunted practice kindjal from his sash and launches a whistling horizontal cut aimed two inches from your charred brow. "
            "His faceted metal eyes stay utterly calm; the Mentat-ghola is testing whether your weirding reflexes and locked vision can survive an act born outside every court rehearsal."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Duck beneath the steel arc by an exact hair's breadth and tap Hayt's sternum lightly without drawing your own blade.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The practice steel whistles across empty air above your skull as your fingertips brush the ghola's breastbone. Hayt lowers the kindjal slowly, acknowledging that your inner sight remains terrifyingly whole.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Your dodge clears the arc cleanly, yet Hayt follows instantly with an unscripted backhand sweep that grazes your forearm—proving with chilling quietness that surprises still bleed through prescience.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "Hayt bows in austere respect, yet murmurs a Zensunni truth that cuts deeper than steel: an Emperor who never needs to watch his opponent's eyes eventually forgets his opponent can change.",
                        "next": "b2_a09_e02",
                    },
                ],
            },
            {
                "text": "Catch Hayt's wrist mid-strike, pivot inside his reach, and force him to explain what Tleilaxu doubt drove his hand.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bone locks cleanly under your grip as the kindjal clatters to the parquet. Breathing hard, Hayt confesses he feared Tleilaxu triggers might strike you before you could guard yourself—and needed proof you could survive him.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "Hayt's Mentat balance counters your wrist-lock with explosive speed, hurling you half a step back against a wooden pillar. Both of you freeze, shaken by how lethal the ghola's reflex body truly is.",
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": "Disarming him calms your pulse, yet Chani rushing in at the sound of clattering steel draws her crysknife on Hayt—leaving raw suspicion smoldering between your wife and your dead friend's copy.",
                        "next": "b2_a05_e02",
                    },
                ],
            },
            {
                "text": "Stand motionless without flinching and let Hayt decide himself whether to halt the blade short of your scarred face.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The flat steel shudders to a halt a breath from your cheek, quivering in Hayt's grip. Something profoundly human cracks behind his metallic lenses as he drops the knife and whispers your boyhood name.",
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": "The tip nicks a thin crimson line across your cheekbone before Hayt wrenches his wrist away in horror. He backs toward the doorway, terrified by how close his conditioning came to finishing the arc.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Standing still proves supreme trust in Duncan's ghost—yet also reveals to Hayt's sharp Mentat mind how weary you have grown of dodging every knife aimed at your chest.",
                        "next": "b2_a05_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Flow straight inside the whistle of steel by sound and air-pressure alone, stripping the kindjal out of Hayt's fingers.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Without consulting prescience at all, your prana-bindu nerves ride the wind-shear of the blade, twist Hayt's elbow, and leave his own weapon balanced cleanly across your open palm. He laughs in genuine wonder.",
                        "next": "b2_a05_e02",
                    },
                    {
                        "text": "Your blind deflection jars the kindjal loose, though its guard bruises your knuckles sharply. Even wounded, proving your muscles fight independently of oracle memory lifts a cold weight off your chest.",
                        "next": "b2_a09_e02",
                    },
                    {
                        "text": "Fighting purely by flesh and breath exhilarates you for three seconds—until Chani watching from the archway sees the rare smile fade as you remember why flesh alone cannot defeat a Guild-veiled plot.",
                        "next": "b2_a05_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e19",
        "title": "The Atomic Petition of the Great Houses",
        "prose": (
            "Inside the cavernous hall of treaties, Landsraad seal-ribbons snap open across dark Caladan oak. "
            "Three envoys flanked by a Spacing Guild monitor demand formal inquiry under the Great Convention: "
            "the Stone Burner at Otheym's house carried atomic fuel, yet your own Fedaykin sealed the glass crater before independent probes arrived. "
            "Stilgar stands bristling behind your throne while a Tleilaxu observer smiles faintly from the upper gallery, waiting to see how an eyeless Emperor argues law."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Present the radiation telemetry openly and turn the Great Convention directly against the Guild freighters that smuggled atomic fuel.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp chain of isotope signatures pins the smuggling route onto unlicensed Guild holds. The Landsraad envoys murmur in stunned alarm while the Guild monitor shifts uneasily behind his spice-tinted visor.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "The Guild monitor smoothly invokes neutral transit immunity and counters with fresh demands for orbital inspections over Arrakis—turning your counter-accusation into a bruising legal stalemate.",
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": "Exposing the smuggling corridor rattles the Landsraad, yet the Tleilaxu observer in the gallery scribbles calmly: you just revealed how much your spies know—and how little proof you hold against Edric himself.",
                        "next": "b2_a09_e03",
                    },
                ],
            },
            {
                "text": "Remind the envoys quietly that whoever controls melange defines the Great Convention, and dismiss their petition unread.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A single reference to halting Guild spice rations drains the color from every ambassador's face. The sealed petitions slide back into velvet satchels as Stilgar smirks grimly beside your throne.",
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": "Your blunt imperial threat silences the floor, yet unites three wavering Minor Houses behind the conspiracy out of sheer terror that a blind tyrant now rules without constitutional check.",
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": "Wielding the spice chokehold saves an afternoon of debate, while Stilgar quietly realizes how effortlessly Arrakis's sacred ecology has been turned into a galactic bludgeon.",
                        "next": "b2_a05_e03",
                    },
                ],
            },
            {
                "text": "Grant the Landsraad full access to the vitrified crater while insisting Korba's arrested Qizarate accomplices testify before them.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Opening the crater to neutral inspection steals the conspirators' favorite slander overnight. Even skeptical ambassadors bow with fresh respect when you offer transparent justice despite your own ruined eyes.",
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": "Stilgar objects furiously afterward that letting off-world unbelievers trample Fremen streets invites spies into Arrakeen's heart and makes the Emperor look like a defendant in his own capital.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "Among the neutral surveyors granted crater access slips a Tleilaxu Face Dancer wearing a minor geologist's badge—quietly mapping the Keep's guard rotations while everyone watches Korba's dossier.",
                        "next": "b2_a05_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-reference the burner's fission residue against Ixian mining manifests to name the exact syndicate that forged the casing.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "You recite alloy ratios, smelter lots, and CHOAM shipping waivers straight from memory without glancing at a single scroll. The Guild monitor's poise shatters as Stilgar snaps warrants across the hall.",
                        "next": "b2_a05_e03",
                    },
                    {
                        "text": "Your flawless deduction exposes a tangled shell network across four planets, yet the legal trail dead-ends inside a Guild-protected clearinghouse—proving how deeply the conspiracy permeates imperial finance.",
                        "next": "b2_a09_e03",
                    },
                    {
                        "text": "Dazzling the council with unassisted Mentat recall crushes the Landsraad petition, yet the Tleilaxu watcher upstairs smiles softly—knowing cold brilliance cannot guard a man against grief inside his own house.",
                        "next": "b2_a05_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e20",
        "title": "Irulan's Ink Beside the Shadowed Alcove",
        "prose": (
            "Dusk cools the marble loggia overlooking the Keep's water-walled gardens where Irulan sits with a ridulian chronicle pad resting across her knees. "
            "Hearing your unhurried footsteps, the Bene Gesserit princess rises with stiff imperial grace, though her stylus trembles faintly against the parchment. "
            "She smells of jasmine oil and sharp guilt; staring into your dark, unseeing sockets, she tries to read whether the oracle already knows what bitter compound she has been slipping into Chani's food."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Ask Irulan calmly what entry her secret history will write when a conspirator watches her husband walk blind past her table.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Irulan's breath stops short as ink blots across the ridulian sheet. In a brittle whisper she denies any hand in the Stone Burner, yet her trembling pulse already cracks toward future confession.",
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": "Bene Gesserit pride stiffens Irulan's chin instantly. She replies coolly that if you truly wished a loyal consort instead of a gilded hostage, you would not have reduced her to a palace clerk.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "Your barbed irony frightens her into guarding her tongue tonight—yet confirms to her Sisterhood training that you suspect far more than you can safely punish without sparking civil war.",
                        "next": "b2_a09_e04",
                    },
                ],
            },
            {
                "text": "Tell Irulan gently that you know she had no wish for your blinding, and leave her room to abandon Wallach IX's web.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unexpected mercy breaches decades of Sisterhood armor. Tears glitter along Irulan's lashes as she murmurs that she swore never to spill Atreides blood—quietly loosening her loyalty to Reverend Mother Mohiam.",
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": "Irulan recoils suspiciously from your gentleness, convinced a blind oracle only offers kindness when baiting a deeper trap. She bows coldly and excuses herself before another word passes.",
                        "next": "b2_a05_e04",
                    },
                    {
                        "text": "Granting Irulan mercy spares Chani's rival tonight, yet Chani later catches the faint scent of Irulan's jasmine on your cloak and sharpens her own silent watch over every meal tray.",
                        "next": "b2_a05_e05",
                    },
                ],
            },
            {
                "text": "Warn Irulan in dry imperial terms that Reverend Mother Mohiam's ship is already marked for arrest if the Sisterhood meddles further.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Color drains cleanly from Irulan's cheeks at the mention of Mohiam's impending imprisonment. Realizing the Keep's net is closing around her co-conspirators, she bows stiffly and vows strict silence.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "Cornering a Corrino princess stiffens her resolve instead of breaking it. Irulan slips a coded cipher note to a passing garden servant the moment your boots clear the colonnade.",
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": "Your threat fractures the conspirators' trust in one another, yet pushes Irulan into terrified haste—forcing her to question whether her contraceptive poison is saving Chani's life or sealing both their dooms.",
                        "next": "b2_a05_e04",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch one quiet syllable straight into Irulan's guilt-bound nerves and command her to name who stood behind the burner.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Even Bene Gesserit conditioning buckles under your eyeless resonance. Irulan gasps out the names of Edric's tank and Scytale's Face Dancer before clamping both hands over her mouth in horrified tears.",
                        "next": "b2_a09_e04",
                    },
                    {
                        "text": "Trained Sisterhood counter-breathing deflects the worst of your compulsion, leaving Irulan trembling and furious that you dared unleash the Voice upon your own legal wife in the open loggia.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "The raw vocal strike wrings the conspiracy's outline from her lips, yet strips away the fragile human remorse that might one day have made Irulan a faithful guardian for your unborn children.",
                        "next": "b2_a05_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e21",
        "title": "The Smell of Water-Waste in the Barracks",
        "prose": (
            "Torchlight flickers over damp basalt flags in the Fedaykin garrison yard where two young desert fighters from the deep south have just been disarmed after brawling with a Qizarate officer. "
            "They spat the harsh old phrase—water-waste—declaring that Fremen law condemns every blind man to Shai-Hulud, Emperor or not. "
            "Thirty veterans sit motionless along the stone benches with whetstones resting on their knees as you walk straight into the torch-ring alone, unescorted by Stilgar or Hayt."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Order the prisoners' wrist-thongs cut, toss one a wooden training knife, and bid him strike the blind Naib if he can.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The young rebel lunges desperately twice and twice hits empty air before your palm puts him flat on the cobbles. He lies staring upward in stunned tears as the barracks roar Muad'Dib's desert name.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "The fighter refuses to raise wood against the Lisan al-Gaib, dropping to his knees in bitter shame while older veterans mutter that proving martial craft still does not answer ancient water-law.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "You win the yard cleanly, yet Hayt standing under the gate arch notes how swiftly the boys surrendered once they realized they were fighting a legend who already knew every feint before they breathed.",
                        "next": "b2_a09_e05",
                    },
                ],
            },
            {
                "text": "Pardon the young fighters publicly and rebuke the Qizarate officer for punishing Fremen who speak ancestral law without fear.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A deep, fierce murmur of relief rolls across the whetstone benches. Stilgar strides out from the archway with shining eyes as the humbled youths clasp your stillsuit wrist in renewed desert brotherhood.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "The rebuked Qizarate officer bows with icy venom, carrying immediate reports to Korba's circle that the Emperor now shields sedition inside his own elite guard rather than upholding Temple authority.",
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": "Pardoning their harsh words honors Sietch Tabr's honesty, yet plants an unspoken expectation across the whole garrison: they believe you just agreed that your desert walk is only postponed, never canceled.",
                        "next": "b2_a05_e05",
                    },
                ],
            },
            {
                "text": "Sentence both brawlers to dry-erg scout duty under Stilgar's sternest captain so barracks discipline holds without spilling Fremen blood.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Neither side wins a martyr and neither loses face. The veterans nod at the fair desert penance while Stilgar marches the hot-headed scouts out before faction poison can spread through the yard.",
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": "Several southern veterans scoff quietly that sending truth-speakers to remote dunes looks suspiciously like imperial exile—echoing the old Harkonnen habit of burying inconvenient voices in the sand.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "Order returns to the courtyard torches, yet Stilgar lingers beside your elbow to ask in a low voice how many more garrisons share the boys' quiet dread beneath their discipline.",
                        "next": "b2_a05_e06",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Walk blind through a sudden three-man sparring circle, deflecting every practice stroke until the whole yard falls silent.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your body blurs in pure prana-bindu economy—parrying wooden edge, sweeping a boot, and tapping three chests in two heartbeats without grazing a torch. The garrison erupts in fierce, weeping Fedaykin cheers.",
                        "next": "b2_a05_e05",
                    },
                    {
                        "text": "Your third parry snaps clean, yet a sudden white stab behind your charred brow forces you to halt two breaths early. Stilgar steps smoothly into the ring before anyone notices your breathing catch.",
                        "next": "b2_a09_e05",
                    },
                    {
                        "text": "Mastery settles the mutiny instantly, yet Hayt watching beside the well frowns deeply: proving you are deadlier blind than seeing only deepens the gulf separating Muad'Dib from mortal men.",
                        "next": "b2_a05_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e22",
        "title": "A Hair's Breadth Where the Vision Blurs",
        "prose": (
            '"When the oracle stumbles by the width of a single tile, the whole empire hears the crack." '
            "--Words of Muad'Dib, Recorded by Harq al-Ada.\n\n"
            "Crossing the soaring basalt nave of the Grand Audience Hall alone at midnight, your boot-sole snags a loose mosaic tessera—one millimeter out of place, utterly absent from your locked memory. "
            "Cold sweat beads along your stillsuit collar as an icy smear of prescient gray fog washes across the far pillars. "
            "Somewhere beneath these arches, Guild Navigator Edric's spice-gas veil or a Tleilaxu Face Dancer is bending tomorrow out of true."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Freeze in place, slow your heartbeat, and probe the gray static to locate which corridor conceals the Guild Navigator's veil.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Following the negative shadow like a hunter tracking wind-scoured tracks, you trace the murk directly to the ambassadorial wing where Edric's suspended tank floats in orange melange vapor.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "Pressing straight into another oracle's interference slams a violent migraine across your temples. You catch a fluted basalt column to steady yourself as blackness threatens to swallow your inner map.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "Locating Edric's blur confirms the conspiracy is active inside the Keep tonight—yet reveals a far more terrifying void farther down the road where your vision splits around an unseen birth.",
                        "next": "b2_a09_e06",
                    },
                ],
            },
            {
                "text": "Summon Hayt quietly to the dark nave and ask his unclouded Mentat intellect to sweep what your blinded oracle cannot perceive.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hayt's steel lenses scan the loose tessera, fresh chisel grit, and a faint smudge of Tleilaxu boot-wax leading toward the cistern stairs—evidence pure logic catches where prophecy goes deaf.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "Admitting a crack in your prescient armor alarms Hayt more than any assassin could. He tightens the guards around the nave, warning that an oracle who relies on a ghola walks on razor-thin ice.",
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": "While Hayt examines the pried tile with clinical focus, he notices how grateful you sound for a single unpredictable flaw—realizing part of you longs for the vision to break completely.",
                        "next": "b2_a05_e06",
                    },
                ],
            },
            {
                "text": "Step deliberately off the remembered path onto an unmapped side colonnade to feel real darkness again for five raw heartbeats.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your shoulder brushes cool rough stone in true, unscripted midnight—terrifying and intoxicating at once. For five wild seconds you are a free mortal man again before duty pulls you back onto the track.",
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": "Stepping outside the lock plunges your skull into dizzying vertigo; your shin strikes an unseen bronze urn that booms through the empty hall and brings alarmed Fedaykin racing with drawn blades.",
                        "next": "b2_a05_e06",
                    },
                    {
                        "text": "That brief taste of true blindness confirms a bitter secret: you could smash the oracle's cage tonight by walking off-script, yet doing so would leave Chani and your children defenseless against Scytale.",
                        "next": "b2_a05_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Widening your temporal aperture beyond the Guild fog, glimpse the shimmering double-shadow forming behind Chani's fate.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Beyond Edric's muddy screen, your stretched sight catches an impossible golden shimmer—not one future, not one heir, but a hidden turbulence no Tleilaxu master or Bene Gesserit witch can ever calculate.",
                        "next": "b2_a09_e06",
                    },
                    {
                        "text": "Forcing your mind past the Navigator's interference sears your sinuses with raw spice-burn and drops you to one knee on the mosaic, tasting salt while the golden outline slips back behind mist.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "Even a fleeting glimpse of that unmapped horizon shakes the iron certainty of your walk—whispering that your locked memory was never meant to survive past Sietch Tabr's birth-chamber.",
                        "next": "b2_a05_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e23",
        "title": "Chani's Fear of the Automaton Emperor",
        "prose": (
            "High above Arrakeen's midnight lamps, spice-coffee cools untouched beside your low woven divan. "
            "Chani sits knees pressed against yours, guiding your knuckles up along the warm pulse beating beneath her jaw. "
            "Her voice breaks with a fierce honesty no counselor in the Imperium dares utter: she can endure blackened sockets, Fremen gossip, and Tleilaxu assassins, "
            "yet watching her Usul walk through every room like a wound-up Ixian clockwork statue is freezing the heart inside her chest."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Hold Chani close and swear that once Korba's plot breaks, you will drop the vision and return to Sietch Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani presses her forehead hard against your temple, drinking in the promise of clean desert rock and dry sietch air. Warmth floods back into her hands as she vows to prepare the flight south.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "Chani withdraws an inch and listens closely to your pulse beneath her thumb—whispering mournfully that even now your heartbeat carries the steady, unhurried rhythm of a man telling a mercy-lie.",
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": "Promising Sietch Tabr lights fierce hope in her chest, yet Alia standing silent outside the hanging curtain shivers—knowing the birth-chamber waiting in Tabr holds a far sharper price than Arrakeen.",
                        "next": "b2_a09_e07",
                    },
                ],
            },
            {
                "text": "Confess quietly that every locked step you endure is the sole shield buying her these last precious months alive.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chani goes utterly still as the terrible weight of your sacrifice finally settles over her. She kisses your charred eyelids softly and whispers that she will walk beside you without complaint until the end.",
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": "Desert fury flares beneath Chani's grief: she refuses to be treated like a fragile blossom preserved inside a glass jar while you turn yourself into an inhuman statue to stretch her days.",
                        "next": "b2_a05_e07",
                    },
                    {
                        "text": "Speaking the bare truth strips away the lonely wall between you tonight, yet also alerts Chani's sharp Fremen instincts to hunt down whatever quiet poison is shortening her horizon.",
                        "next": "b2_a05_e08",
                    },
                ],
            },
            {
                "text": "Ask Chani to change something small in the room right now—move a lamp, spill a cup—so both of you taste surprise again.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "With a sudden breathless laugh through tears, Chani sweeps a silver incense dish off the low chest and pulls you down onto the rugs. For one luminous hour, prophecy yields to living desert warmth.",
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": "Chani shifts a brass pitcher across the stone ledge, yet watches your hand hesitate inches short of its new rim—reminding both of you how helpless your body becomes the moment memory slips.",
                        "next": "b2_a09_e07",
                    },
                    {
                        "text": "Playing at rebellion against time heals Chani's spirit for the night, while Alia beyond the doorway feels the tiny ripple shudder through the prescient weave like a pebble dropped into black glass.",
                        "next": "b2_a05_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a04_e24",
        "title": "The Eyeless Walk Toward the Judgment Hall",
        "prose": (
            "Dawn breaks bronze across the jagged heights of the Shield Wall as brass summoning-horns echo through your colossal Keep. "
            "In the vaulted judgment chamber ahead, Bijaz waits in chains beside Korba's sealed treason scrolls, while in the darker corridors beyond, Tleilaxu whispers and Irulan's remorse tighten around Chani's fate. "
            "Refusing every guide's elbow, you step out onto the polished obsidian runway—walking solely by locked prescient memory as Stilgar and Hayt fall silently into step behind an eyeless Emperor."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "March straight toward the high tribunal doors to break Bijaz's riddles and put Korba on trial before every Naib.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your footsteps ring like measured iron down the obsidian nave. Stilgar swings the bronze tribunal doors wide ahead of you, ready to drag every Qizarate conspirator into harsh desert daylight.",
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": "Several Naibs lining the hall still shift uneasily at the sight of blackened sockets ascending the dais, forcing Stilgar to plant his banner sharply beside the throne before proceedings can begin.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "Focusing your full wrath on Korba's courtroom spectacle satisfies Fremen justice today, yet Hayt's gleaming steel eyes track an unseen messenger hurrying toward the Tleilaxu embassy while the horns blow.",
                        "next": "b2_a09_e08",
                    },
                ],
            },
            {
                "text": "Pause beneath the threshold arch to murmur to Stilgar that every mile of this blind walk leads straight back to Shai-Hulud.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stilgar's hand tightens around his crysknife pommel as solemn desert understanding passes between you. He bows his head low and vows to guard your house faithfully until the open erg calls you home.",
                        "next": "b2_a05_e01",
                    },
                    {
                        "text": "Stilgar protests hoarsely that Arrakis still needs its Mahdi alive and seated, refusing to speak of desert exile while traitors like Korba still draw clean sietch water beneath your roof.",
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": "Your quiet farewell steadies the old Naib, yet Hayt overhearing beside the pillar narrows his metallic lenses—grasping for the first time that you have already accepted the exact hour of your fall.",
                        "next": "b2_a09_e08",
                    },
                ],
            },
            {
                "text": "Turn one beat aside toward the shadowy inner archive where Irulan's fear and Scytale's hidden ultimatum are converging.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trusting the faint tremor where your locked vision begins to split, you veer into the quiet side passage ahead of the court—intercepting the conspiracy's heart before its final bargain can be sprung.",
                        "next": "b2_a09_e08",
                    },
                    {
                        "text": "Delaying the tribunal sends murmurs rippling across the waiting Naibs as Stilgar hastens after your sudden turn, frustrated that palace intrigue again pulls Muad'Dib off the straight Fremen road.",
                        "next": "b2_a05_e08",
                    },
                    {
                        "text": "Stepping toward the silent archive brings you straight into the gathering storm around Chani's bloodline—where neither metal eyes nor locked memory will be enough to hold back what waits ahead.",
                        "next": "b2_a05_e01",
                    },
                ],
            },
        ],
    },
]
