"""Book IV (God Emperor of Dune) · Arc 11: The Idaho River Bridge, Lasgun Ambush, Moneo's 'Siaynoq!' & Boiling Blue Smoke.

24 bespoke SweepWeave 0.1.9 encounters (b4_a11_e01 .. b4_a11_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a11_e01",
        "title": "The Royal Cart Rolls Onto the Span",
        "prose": (
            "\"Bridges are the arrogance of rivers denied their right to divide the living from the dead.\" "
            "—The Stolen Journals. "
            "Wet basalt gives way to iron expansion plates as your armored Ixian royal cart rolls onto the high suspension span over the Idaho River. "
            "Two hundred meters below, white rapids churn inside the granite gorge while rain mist curls upward like incense. "
            "Hwi Noree sits quietly inside the gilded side-bay, and Majordomo Moneo paces beside your ribbed flank, scanning the dripping western cliffs."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Order the Ixian treads forward at ceremonial pace without glancing up toward the misted crags.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo matches the steady cadence of your heavy carriage without breaking stride, honoring the terrible poise you keep while crossing an open span built for betrayal.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "Moneo's fingers tighten visibly against the wet brass rail, silently protesting a stately crawl that turns your massive, water-vulnerable frame into an unmissable target above the river.",
                        "next": "b4_a11_e10",
                    },
                    {
                        "text": "Your serene procession deceives the trailing Fish Speaker escort into holding back at the bridgehead, isolating the royal cart precisely where an unseen sniper can strike cleanly.",
                        "next": "b4_a11_e11",
                    },
                ],
            },
            {
                "text": "Speak softly to Hwi Noree of old Tuono's wedding lanterns while keeping Moneo within earshot.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi answers with gentle warmth that softens the iron air of the bridge, and Moneo lowers his chin in quiet gratitude for one unhurried human breath.",
                        "next": "b4_a11_e10",
                    },
                    {
                        "text": "Moneo interrupts with clipped administrative urgency, reminding you that squall winds off the eastern heights are freshening and that the enclosed village lies far ahead.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Hwi notices that your tender words carry the cadence of farewell rather than courtship, and a quiet tear gathers along her lash before she hides it.",
                        "next": "b4_a11_e09",
                    },
                ],
            },
            {
                "text": "Question Moneo sharply about why the forward Fish Speaker outriders thinned out past the tollgate.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo admits without flinching that Nayla rerouted the vanguard under your older sealed directive, meeting your ancient eyes with weary, unshakable comprehension of the trap.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Moneo bristles at the sudden accusation in your voice, insisting that every protocol along the Royal Road was signed by your own chamber seal before dawn.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "Pressing Moneo forces a micro-twitch in his jaw that betrays he already recognized his daughter's quiet hand behind the missing scouts long before the bridgehead.",
                        "next": "b4_a11_e10",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the vibration of iron decking and rising river humidity through your vast ventral segments.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Every tremor of the suspension cables translates through your sandtrout skin like drum-sand in the deep bled, mapping exact stress nodes and fatal wet air below.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "The rising moisture off the swollen Idaho River prickles fiercely across your lower plates, forcing an involuntary spasm through your tail that rocks the armored chassis sideways.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Beneath the wind-hum of the steel stays, your desert-tuned senses catch the faint dry click of a weapon tripod settling onto granite high above the gorge.",
                        "next": "b4_a11_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e02",
        "title": "Raindrops on Sandtrout Hide",
        "prose": (
            "A vagrant gust slices beneath the arched weather-canopy of your armored cart, flinging cold needles of rain directly across your exposed dorsal ridges. "
            "Each droplet hisses against the living sandtrout skin, leaving pale pinpricks of burning silver and curling wisps of acrid blue vapor on the damp breeze. "
            "Beside your cowl, Hwi Noree catches her breath in horrified pity, reaching immediately with the heavy fold of her ambassadorial cloak to shelter your ancient face while Moneo watches in tense silence."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Ancestral_Self",
        "power": "Power_DesertWay",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Accept Hwi's shielding cloak and let her feel the fragile warmth still trapped beneath your armor.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi folds the dry wool gently around the rim of your cowl, smiling through rain mist as though her mortal tenderness could hold back an entire ocean.",
                        "next": "b4_a11_e10",
                    },
                    {
                        "text": "A sharp reflex of the Worm snaps your neck away from her touch, leaving Hwi's outstretched hand trembling in the damp wind while Moneo freezes beside the rail.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Allowing Hwi close enough to brush the smoking droplets exposes just how thin the barrier between your human heart and lethal water has truly grown.",
                        "next": "b4_a11_e12",
                    },
                ],
            },
            {
                "text": "Command Hwi back beneath the sealed Ixian plating before the squall worsens across the gorge.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi obeys your protective cadence and retreats inside the cushioned bay, yet keeps her luminous gaze fixed steadfastly upon the pale wisps curling from your shoulder.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Hwi gently refuses the shelter, reminding you that she was fashioned to endure your sorrow beside you rather than hide safely behind Ixian glass and brass.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "Your sharp insistence draws Moneo's eyes to the brittle heat in your voice, confirming his quiet dread that you fear for Hwi far more than yourself.",
                        "next": "b4_a11_e10",
                    },
                ],
            },
            {
                "text": "Endure the stinging drizzle openly and remind Moneo that a true sandrider never begs clouds for mercy.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows to the severe desert pride ringing through your words, recognizing the old Fremen stubbornness that outlived the greening of Rakis by thirty-five hundred years.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "Hwi murmurs softly that pride will not dry the Idaho River below them, and the stinging droplets flare brighter blue along your flank as if agreeing.",
                        "next": "b4_a11_e10",
                    },
                    {
                        "text": "While you boast of desert austerity, the fine acid-sweet smoke drifting leeward marks your exact center of mass against the gray rain for eyes watching overhead.",
                        "next": "b4_a11_e11",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Seal your dorsal sandtrout pores tight in rhythmic desert discipline to shed the stinging spray.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Billions of symbiotic membranes interlock across your spine in silver stillness, turning cold raindrops into harmless beads that roll cleanly off onto the iron deck.",
                        "next": "b4_a11_e10",
                    },
                    {
                        "text": "Clamping the living skin suppresses the sting only at the cost of rising internal fever, driving a deep pre-worm rumble through the carriage floor beneath Hwi's slippers.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "Your sealed hide silences the telltale blue wisps, yet the sudden hush convinces Moneo that you are bracing your monstrous body for immersion rather than mere rain.",
                        "next": "b4_a11_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e03",
        "title": "Moneo's Hand on the Cable Rail",
        "prose": (
            "Halfway past the first granite pylon, Majordomo Moneo rests his weathered bare palm against a thick suspension stay humming in the gorge wind. "
            "He has survived forty years beside your shifting temper by reading subtle tremors—both in the Worm's great bulk and in the silences of men. "
            "Now his gaze drifts toward the empty rain-streaked escarpment where no Fish Speaker banner flutters, and you hear his breathing slow into the fatal clarity of a father recognizing his child's work."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Ask Moneo plainly whether he would still choose his daughter's survival over your unbroken reign.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo answers without evasion that every father hopes his child outlives the cage, and his eyes shine with fierce, sorrowful pride as he looks back up.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Moneo flinches as though struck by a lash, protesting that he has served your Golden Path faithfully and never sought to weigh Siona's life against your throne.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "His sudden composure betrays that he already made that choice weeks ago in Dar-es-Balat, quietly sealing your journals so Siona's triumph would never erase your lesson.",
                        "next": "b4_a11_e13",
                    },
                ],
            },
            {
                "text": "Release Moneo from his courtly oath now and bid him run back toward the solid bridgehead.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo shakes his head with quiet dignity, laying his palm back on your armored carriage frame and declaring that a majordomo walks the last mile beside his Lord.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "Moneo laughs bitterly into the wet wind, asking what life remains for an old servant once the Tyrant finally steps off the stage he built.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Your offer of mercy confirms beyond doubt that death waits ahead on this span, hardening Moneo's resolve to witness Siona's victory with his own mortal eyes.",
                        "next": "b4_a11_e11",
                    },
                ],
            },
            {
                "text": "Warn Moneo that his rebel daughter cannot comprehend the chaos her triumph will unchain across space.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo nods gravely, murmuring that famine and scattering will taste bitter to those who never knew your Peace, yet whispering that wildness is the price of survival.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Moneo challenges you softly for the first time in decades, saying that you bred Siona precisely to shatter your certainty rather than recite your lectures obediently.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Your dark warning echoes up the wet wind, steeling Moneo's heart against the terror of the fall while leaving him certain that chaos is your secret wish.",
                        "next": "b4_a11_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the shimmering web of Moneo's final breaths where your oracle sight stops just short of Siona.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The spice-trance illuminates every line of Moneo's steadfast loyalty ending in radiant air, framed by the exhilarating dark void where his daughter's free hand waits unseen.",
                        "next": "b4_a11_e11",
                    },
                    {
                        "text": "Your prescient thread snaps abruptly against the Siona-shield around this bridge, stinging your temples with a sudden blinding vertigo that forces Moneo to steady your cowl.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Inside the shattered future lines, you glimpse not Moneo's fear but his ecstatic final cry—proving your faithful servant will die more illuminated than any Fish Speaker.",
                        "next": "b4_a11_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e04",
        "title": "The Blind Spot on the West Cliff",
        "prose": (
            "Above the bridge's western anchorage, rain-darkened limestone shelves rise through tangled cedar scrub into low clouds. "
            "Your three-thousand-year spice vision sweeps the crags effortlessly: you sense wet moss loosening, a mountain hawk sheltering under granite overhang, and three distant Fish Speaker sentries idling near the ridge trail. "
            "Yet directly above the primary suspension cables hangs a crisp, singing void—an absolute hollow in time where Siona Atreides and Duncan Idaho kneel completely hidden from every oracle."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Savor the singing blind spot above the gorge as the finest masterpiece of your three-millennia breeding program.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A fierce, quiet joy floods your ancient breast; after thirty-five centuries of suffocating certainty, humanity finally holds a blade you genuinely cannot watch fall in advance.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "Old Muad'Dib's wary instinct recoils within your bloodline, recoiling against the vulnerability of walking blind beneath hostile crags where a single beam could end everything.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Your unmistakable smile as you gaze into empty mist unsettles even the distant watchers, making Siona wonder whether her greatest secret ambush was staged by you.",
                        "next": "b4_a11_e14",
                    },
                ],
            },
            {
                "text": "Tilt your cowl toward the darkened cliff and calculate the ambush solely through cold Mentat geometry.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Angles of elevation, cable tension, and rain refraction click neatly into place; even without prescience, pure tactical logic pinpoints the exact limestone ledge Siona chose.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Cold geometry maps the cliff efficiently, yet fails to predict the wild human fury in Duncan Idaho's chest or how cleanly Nayla will obey her impossible oath.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "Measuring the cliff like a chessboard strips away your wonder, reminding you how dangerously easy it remains for a Tyrant to reduce living rebels to mere angles.",
                        "next": "b4_a11_e12",
                    },
                ],
            },
            {
                "text": "Signal the Fish Speaker escort behind you to halt outside the blast shadow of the span.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your raised vestigial hand checks the marching priestesses at the stone abutment, sparing dozens of devoted lives from plunging down when the steel cables part.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "The escort commander hesitates in bewildered alarm, half-tempted to rush onto the bridge despite your signal because her vows forbid abandoning the God Emperor unguarded.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "Clearing the rear span strips away any excuse for hesitation on the cliff above, giving Siona an unobstructed kill-zone with no innocent guards left in her sights.",
                        "next": "b4_a11_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe the luminous boundary around Siona's void to sense every shadow rippling outward from her hidden choice.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though Siona herself stays pure darkness to your oracle eye, the silver wake around her bends like starlight around a massive moon—proving the Scattering already lives.",
                        "next": "b4_a11_e12",
                    },
                    {
                        "text": "Forcing spice sight against her genetic shield scorches your optic nerves with bitter melange glare, leaving a ringing headache behind your brow as thunder rolls across the chasm.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "By watching the disturbed probabilities around Duncan's heartbeat instead of Siona's, you catch his silent agonizing discovery that Hwi Noree rides beside you on the doomed cart.",
                        "next": "b4_a11_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e05",
        "title": "Hwi's Unguarded Question",
        "prose": (
            "\"They built me in a no-globe to be his ruin, yet I found no monster inside the iron shell—only the loneliest boy in history.\" "
            "—The Tuono Wedding Chronicle. "
            "Within the low shelter of the armored cart, Hwi Noree leans across the brass divider and lays her ungloved hand gently against the human cheek framed inside your pale gray cowl. "
            "Her amber eyes reflect the wet sheen of the steel cables overhead as she asks quietly whether you are riding to Tuono for a wedding or for release."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell Hwi honestly that loving her made thirty-five centuries of solitude worth bearing at the very end.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi presses her forehead briefly to your cowl with unclouded tenderness, thanking you for gifting her the truth instead of another hollow imperial parable before the storm breaks.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Hwi's gentle grip stiffens in sudden anguish; she begs you to turn the cart back to the Citadel if even one heartbeat of mortal joy remains possible between you.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "Your confession echoes down the carriage rails to Moneo, revealing that the Ixian trap succeeded in piercing your armor—yet strengthened rather than derailed your final sacrifice.",
                        "next": "b4_a11_e15",
                    },
                ],
            },
            {
                "text": "Answer with austere reserve that the Golden Path permits neither weddings nor reprieves once Siona walks free.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi withdraws her hand gracefully without bitterness, bowing her dark head to the terrible grandeur of a duty larger than both your mortal hearts combined.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "Pain flashes swiftly across Hwi's translucent poise; she accuses you softly of hiding behind cosmic necessity whenever a living soul dares ask you to stay.",
                        "next": "b4_a11_e15",
                    },
                    {
                        "text": "Even while you recite the cold mathematics of survival, a single trembling muscle beside your lip betrays to Hwi how desperately you wish you could refuse the river.",
                        "next": "b4_a11_e13",
                    },
                ],
            },
            {
                "text": "Whisper gently about Duncan's fire and ask whether she truly bears no regret for choosing your cart.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi smiles with radiant sorrow, saying Duncan gave her mortal warmth for one stolen night, whereas you entrusted her with the unbroken silence of three thousand years.",
                        "next": "b4_a11_e15",
                    },
                    {
                        "text": "Color rises along Hwi's throat at the sudden mention of Duncan; she asks quietly why even gods must test the wounds of those who already chose them.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Speaking Duncan's name aloud makes Hwi glance involuntarily toward the misted crag above, catching a faint glint of lenses just before the clouds swallow it.",
                        "next": "b4_a11_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Summon Chani's tender cadence from your ancestral chorus to answer Hwi with unvarnished mortal grace.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your mother's desert sweetness steadies your voice across millennia, wrapping Hwi in a serene Fremen farewell that honors water, love, and the courage to meet ending cleanly.",
                        "next": "b4_a11_e13",
                    },
                    {
                        "text": "Opening the ancestral chorus in high stress invites a sudden clamor of competing ghosts behind your eyes, forcing you to clamp Harum's iron discipline back down swiftly.",
                        "next": "b4_a11_e15",
                    },
                    {
                        "text": "Hwi recognizes a vanished woman's fierce gentleness beneath your ancient cadence and whispers that she never imagined she would meet your mother on the bridge to Tuono.",
                        "next": "b4_a11_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e06",
        "title": "Nayla's Prayer Above the Gorge",
        "prose": (
            "Far up the slick western face, hidden inside dripping cedar boughs, Fish Speaker Nayla braces a banned military lasgun across a granite lip. "
            "Rain runs unchecked down her square, devoted cheeks as she sights directly onto the bridge's northern cable anchor. "
            "No heretic ever held fiercer faith: months ago in the Citadel, you looked straight into her ecstatic eyes and swore her to obey Siona Atreides in all things—even unto the death of God."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Let the paradox of your own command stand unbroken, trusting fanaticism to devour itself at last.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You hold your peace beneath the wet iron girders, letting the ultimate irony of obedience play out: a priestess slaying her deity strictly because He commanded her devotion.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "Moneo senses your willful stillness and whispers sharply that leaving a zealot's finger upon a lasgun trigger invites senseless ruin no prophecy can tidy afterward.",
                        "next": "b4_a11_e15",
                    },
                    {
                        "text": "Up on the cliff, Siona shivers with sudden nausea watching Nayla's rapturous smile, realizing too late how deeply the Tyrant's conditioning shaped even her own weapon.",
                        "next": "b4_a11_e16",
                    },
                ],
            },
            {
                "text": "Tilt the cart's bronze horn and sound a single low Fish Speaker muster-note across the chasm.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The mournful brass note reverberates off canyon stone like an ancient Siaynoq bell, granting Nayla absolution in her heart before she depresses the firing stud.",
                        "next": "b4_a11_e15",
                    },
                    {
                        "text": "The blast startles the rear escort into raising their las-carbines along the bridgehead, turning a clean assassination into a hair-trigger standoff across the rain-slick road.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "Hearing the familiar ritual cadence makes Nayla's grip tremble for one wild heartbeat, nearly shifting her aim from the suspension cables onto the royal carriage itself.",
                        "next": "b4_a11_e14",
                    },
                ],
            },
            {
                "text": "Remark quietly to Moneo that blind devotion is always more lethal than open rebellion.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo nods solemnly into the rising mist, admitting that Nayla's terrifying purity always frightened him far more than Siona's honest hatred ever did.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "Moneo replies tightly that you forged the Fish Speakers with your own hands, leaving no one else to blame when their terrible piety finally matures.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "Your quiet epitaph on fanaticism drifts straight to Hwi's ears, making her grip the carriage rim as she finally understands whose hands hold the ambush above.",
                        "next": "b4_a11_e15",
                    },
                ],
            },
            {
                "text": "[VOICE] Project a single resonant bass syllable upward through canyon acoustics to test Nayla's competing oaths.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your pitch-calibrated thunder climbs the wet granite wall, steadying Nayla's trembling wrist while sealing her terrible conviction that firing upon the cables fulfills God's highest will.",
                        "next": "b4_a11_e14",
                    },
                    {
                        "text": "The canyon echo distorts your harmonic resonance against rushing river roar, jarring Hwi and Moneo on the bridge while failing to shake Siona's defiant command above.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "Nayla weeps with ecstatic relief upon hearing your unmistakable command timbre, mistaking your test for direct divine permission to fire early upon the steel anchor.",
                        "next": "b4_a11_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e07",
        "title": "Duncan's Swordmaster Reckoning",
        "prose": (
            "On the misty granite shoulder beside Siona, the newest Duncan Idaho ghola lowers his rain-streaked field glasses, his knuckles bloodless around the brass housing. "
            "For weeks he trained his antique swordmaster wrath upon the colossal Worm who corrupted Atreides honor. "
            "Yet down on the steel span rolls Hwi Noree—warm, luminous, irreplaceable—riding directly inside the kill zone beside the Tyrant he swore to drown."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Order your cart to roll cleanly past the midpoint so Hwi's crimson cloak stands unmistakable from the cliff.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your deliberate transparency forces Duncan to confront the full human cost of regicide rather than pretending he strikes only an abstract monster from afar.",
                        "next": "b4_a11_e15",
                    },
                    {
                        "text": "High on the crag, Duncan's fury flares white-hot at the sight of Hwi exposed beneath the canopy, cursing your cruelty for using her like a living shield.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "Seeing Hwi's red cloak sparks a brief, savage struggle between Duncan and Siona above the ledge, delaying the fatal lasgun strike by two precious heartbeats.",
                        "next": "b4_a11_e09",
                    },
                ],
            },
            {
                "text": "Draw the brass side-curtain gently around Hwi's compartment so Duncan's grief cannot stay Siona's hand.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The gilded curtain whispers shut against the wind, preserving Hwi's quiet dignity while denying the distant rebels any sentimental excuse to abort humanity's liberation.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "Hwi touches the drawn curtain with sorrowful perception, whispering that you are trying to spare Duncan an agony he already carries inside his ancient bones.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "Hiding Hwi behind polished brass convinces Duncan for one desperate second that she remained behind in the Citadel, steeling his nod when Siona signals Nayla.",
                        "next": "b4_a11_e15",
                    },
                ],
            },
            {
                "text": "Keep the cart rolling straight and speak an old Caladan fencing proverb aloud to the wet wind.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo recognizes the cadence of ancient House Atreides honor and straightens his spine beside your carriage, honoring the ghosts of old Caladan before the iron breaks.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "Hwi murmurs softly that nostalgia for lost Caladan feels strangely cold above a roaring river where living people are about to pay for three millennia of history.",
                        "next": "b4_a11_e15",
                    },
                    {
                        "text": "Your quiet tribute to old Duncan reminds you that every ghola carries the same stubborn heart—and that this Duncan will survive to anchor Siona's unruly future.",
                        "next": "b4_a11_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e08",
        "title": "Mid-Span Over the Cataract",
        "prose": (
            "The royal cart reaches the dead center of the suspension bridge, where the roadbed bows measurably beneath four tons of pre-worm flesh and Ixian armor plate. "
            "Far beneath the iron grating, the swollen Idaho River boils white around black granite fangs, sending damp chill rushing upward through the floorboards. "
            "Every steel cable groans in the crosswind like a taut bowstring drawn to breaking, while Moneo and Hwi brace themselves beside your immense trembling coils."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Weirding",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Slack the motor governor to a slow roll and surrender the final moment to Siona's unseen timing.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The humming Ixian drive softens into a deep thrum as the span sways gently in the wind; Moneo exhales slowly, knowing the final seal is now beyond recall.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "The sudden drop in speed jars the suspension harmonics of the deck, drawing an anxious glance from Hwi as the steel rails ring sharply beneath her fingers.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "Slowing directly above the deepest white-water channel guarantees that once the cables part, no dry riverbank will catch your falling body short of the lethal rapids.",
                        "next": "b4_a11_e10",
                    },
                ],
            },
            {
                "text": "Gun the Ixian treads hard toward the far abutment to test whether the ambush can still catch you.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The armored treads bite wet steel with a sudden roar, jolting forward across the groaning center plates as Moneo grabs the rail to keep his footing.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "Your sudden acceleration strains the wet cable anchors violently, throwing Hwi back against the cushioned bulkhead while the distant cliffside bursts immediately into crimson light.",
                        "next": "b4_a11_e10",
                    },
                    {
                        "text": "Sprinting only proves to your hidden watchers that the Worm still fears water—provoking an immediate, decisive beam straight across the forward deck stays.",
                        "next": "b4_a11_e16",
                    },
                ],
            },
            {
                "text": "Shift your massive coils slightly leeward to shield Hwi Noree's bay from the howling river gale.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ribbed pre-worm bulk breaks the cold gust cleanly around Hwi's compartment, earning a grateful touch of her fingers against your warm brass harness.",
                        "next": "b4_a11_e10",
                    },
                    {
                        "text": "Shifting four tons off the cart's centerline tips the heavy springs dangerously toward the railing, forcing Moneo to brace both boots hard against the iron deck.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "Sheltering Hwi leaves your upper segments wholly silhouetted against the pale gray cloudbank, giving the high lasgunner an unblocked view of your bridge posture.",
                        "next": "b4_a11_e09",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Coil every nerve and prana-bindu fiber into instantaneous poise before the first red photon strikes.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time dilates into crystalline clarity along your colossal spine; you register the exact microsecond the cliffside air ionizes crimson before sound even crosses the gorge.",
                        "next": "b4_a11_e09",
                    },
                    {
                        "text": "Ancient Bene Gesserit nerve-poise collides sharply with the massive inertia of your sandtrout hide, reminding you that even superhuman speed cannot outrun four tons of falling mass.",
                        "next": "b4_a11_e16",
                    },
                    {
                        "text": "In that dilated heartbeat before impact, you catch Moneo's calm eyes locking onto yours—proving your majordomo has already guessed the exact instant the sky will burn.",
                        "next": "b4_a11_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e09",
        "title": "The Crimson Beam Through Rain",
        "prose": (
            "\"One scarlet thread cut three thousand five hundred years of stillness in less than a breath.\" "
            "—Oral History of the Fish Speakers. "
            "Without warning, a razor of blinding crimson light stabs down from the western crag, vaporizing raindrops along its path into screaming white steam. "
            "Nayla's forbidden lasgun slices directly across the northern tower's primary suspension anchors. "
            "White-hot steel beads shower onto the roadbed while the entire bridge shudders violently like a harpooned leviathan over the boiling Idaho River."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Keep your human eyes wide open to witness the crimson stroke that breaks your own eternal peace.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Blinding scarlet reflection dances inside your spice-blue irises without making you blink; Siona has struck cleanly, and the stifling stillness of three millennia cracks wide open.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "The raw furnace glare sears your retinas as boiling steel sparks rain against your cowl, wringing a reflexive hiss of pre-worm fury from deep inside your throat.",
                        "next": "b4_a11_e18",
                    },
                    {
                        "text": "Staring straight toward the crimson muzzle-flash lets you see Nayla's distant silhouette illuminated like a rapturous saint—ironically executing your liberation by your own hand.",
                        "next": "b4_a11_e19",
                    },
                ],
            },
            {
                "text": "Hurl your heavy cowl down across Hwi's compartment to shield her from the shower of molten steel.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your thick pre-worm crest catches the glowing metallic sparks cleanly, blistering into gray char while keeping Hwi's face untouched inside the shuddering carriage bay.",
                        "next": "b4_a11_e18",
                    },
                    {
                        "text": "The sudden plunge of your heavy upper frame slams into the brass railing, bruising Hwi's shoulder even as the deck beneath the treads pitches sharply starboard.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "Shielding Hwi exposes your unprotected spinal juncture to falling rain and steam, giving the creeping water its first jagged seam into your living armor.",
                        "next": "b4_a11_e17",
                    },
                ],
            },
            {
                "text": "Shout a sharp warning to Moneo as the sheared tower cable whips down through the mist.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo ducks cleanly beneath the shrieking steel lash at your cry, his face lit orange by molten slag as he meets your eyes without a shadow of fear.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "The thunderclap of parting cables swallows half your shout, and Moneo only barely escapes the whistling iron coil by throwing himself hard against the carriage flank.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "Hearing concern for an aging servant in the Tyrant's voice during his own execution moves Moneo to tears before the fractured roadway drops away beneath his boots.",
                        "next": "b4_a11_e18",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Whip your immense armored frame sideways in lightning reflex to counter the tilting bridge deck.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Impossible prana-bindu agility ripples through four tons of muscle, holding the royal cart upright on screeching treads for three extra heartbeats as the girders buckle.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "The violent counter-torque snaps the cart's own axle pins on the heaving deck, tumbling the chassis off its bearings straight toward the shattered railing.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "Holding the cart level for those extra seconds lets you lock eyes briefly with Duncan Idaho on the rim—showing him clearly that you chose not to strike back.",
                        "next": "b4_a11_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e10",
        "title": "Screaming Plasteel and Whipping Stays",
        "prose": (
            "Two primary suspension cables part in rapid artillery-like booms, snapping back across the bridge like red-hot metallic serpents. "
            "One thrashing strand slices clean through the armored cart's Ixian weather-hood, tearing away the gilded canopy and flinging shattered brass plates spinning into the gorge. "
            "Cold rain and rising river mist slam unimpeded across your bare seven-meter hide while Moneo grips the twisted stanchion beside Hwi's smoking compartment."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Endure the whipping steel and raw rain in unbroken stillness so Moneo sees no panic in his Lord.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your monumental composure steadies Moneo amid the shrieking wreckage; he releases the torn rail and straightens into courtly posture as though standing inside your granite audience hall.",
                        "next": "b4_a11_e18",
                    },
                    {
                        "text": "A stray shard of severed plasteel scores a pale furrow across your shoulder, and the stinging rain instantly raises hissing coils of bitter blue smoke around your face.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "Watching you refuse even to flinch as the canopy rips away convinces Hwi that this bridge collapse was not merely foreseen, but quietly invited by your own hand.",
                        "next": "b4_a11_e20",
                    },
                ],
            },
            {
                "text": "Surge forward against the carriage harness to wedge the broken canopy frame over Hwi Noree's head.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Bent Ixian ribs lock protectively above Hwi's bowed shoulders just as a falling tension pulley slams off the rim and bounces wildly into the misty chasm.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "Straining against the steel harness pops three bronze rivets into your soft neck-folds, while the sheared canopy collapses half across Hwi's lap and pins her fast.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "Your desperate protective lunge strips away the godlike mask forever, leaving Moneo stunned by the sight of a fierce human lover tearing at iron bars inside the Worm.",
                        "next": "b4_a11_e18",
                    },
                ],
            },
            {
                "text": "Order Moneo sharply to sever the locking belts so the cart slides free before the cables tangle you.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo slams the Ixian quick-release lever cleanly, freeing your immense length from the snagged steel rigging just as the bridge deck buckles downward toward the white water.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "The rusted pin jams under the grotesque tilt of the chassis, bruising Moneo's knuckles as he wrenches desperately against warped brass while the deck fractures underneath.",
                        "next": "b4_a11_e18",
                    },
                    {
                        "text": "Releasing the harness frees your coiled body to survive impact—yet leaves Hwi's uncoupled passenger seat sliding separately into the screaming abyss beside the sheared girders.",
                        "next": "b4_a11_e19",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Roll your ribbed flanks into a tight Fremen storm-coil to deflect snapping stays and stinging spray.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Ancient Maker instinct tightens your outer segments into living overlapping armor; a whipping steel stay sparks harmlessly across your silvered curve and recoils into empty mist.",
                        "next": "b4_a11_e18",
                    },
                    {
                        "text": "Coiling inside the narrow Ixian chassis crushes the gilded railings outward like dry reeds, accelerating the cart's slide down the groaning incline toward the broken drop.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "Even as your desert-bred hide shrugs off snapping steel, the primal contraction wakes a wave of terrified sandtrout ripples beneath your skin that senses the waiting river.",
                        "next": "b4_a11_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e11",
        "title": "The Roadbed Splits Beneath the Wheels",
        "prose": (
            "A second crimson sweep from Nayla's lasgun saws diagonally across the bridge deck twenty paces ahead, parting reinforced basalt and cross-girders with a sickening metallic screech. "
            "Chunks of glowing roadway drop spinning into the raging mist below. "
            "With a sudden lurch that steals breath from Hwi Noree's lungs, the armored royal cart's forward treads slip over the jagged lip, pitching nose-down toward the roaring silver ribbon of the Idaho River."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Whisper Hwi's name calmly in the rushing wind so her last breath hears gentleness rather than terror.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi answers your whisper with a serene, unafraid smile as the iron deck drops clear, cradling your gaze as though falling through mist were simply stepping home.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "The shriek of tearing crossbeams shreds your gentle tone into rough gasps, leaving Hwi clinging desperately to the tilted armrest while cold gorge air rushes upward.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "Calling only Hwi's name as the span parts awakens a sharp pang of ancient jealousy inside the buried memories of Paul, echoing weirdly against the roar of water.",
                        "next": "b4_a11_e21",
                    },
                ],
            },
            {
                "text": "Jam the reverse motor clutch with your vestigial arm to fight gravity until the final bolt snaps.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sparks erupt from the straining Ixian treads as the cart hangs suspended on one gnarled girder edge for a stunned heartbeat, granting Moneo time to behold the cliff.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "The overloaded drive shaft shears with an explosive crack, pitching the cart even more violently nose-first so that Hwi and Moneo are flung hard against the forward bulkhead.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Fighting the drop exposes the stubborn mortal boy still refusing to die inside the God Emperor, surprising even Siona as she watches the rear treads claw useless air.",
                        "next": "b4_a11_e19",
                    },
                ],
            },
            {
                "text": "Relax your immense frame into the pitch of the falling deck and accept the river waiting below.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Surrendering weight lets the armored chassis drop cleanly free of the jagged burning girders, sparing your companions the added horror of being crushed beneath tumbling basalt blocks.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Your sudden calm feels monstrous to the terrified part of Hwi's Ixian heart; she clutches your cowl and asks silently why you did not even try to live.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "Letting go cleanly marks the exact second three millennia of prescient tension snap loose—filling your ribs with an astonishing, weightless relief before the freezing water strikes.",
                        "next": "b4_a11_e20",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your spice-sight downward into the foaming rapids to choose the exact angle of impact.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Through tearing vapor you map the submerged granite ledges below and twist your immense weight just enough to glance off a submerged shelf toward the shallower bend.",
                        "next": "b4_a11_e19",
                    },
                    {
                        "text": "Swirling river turbulence and Siona's lingering blind shadow blur the landing point into broken foam, leaving your oracle mind dazzled just as the abyss rushes upward.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Guiding the fall toward survival on the gravel bank guarantees your sandtrout will scatter toward the dry Sareer—yet dooms the crushed passenger bay to strike stone first.",
                        "next": "b4_a11_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e12",
        "title": "Moneo's Cry of Siaynoq",
        "prose": (
            "As the severed bridge span folds downward into empty mist, Majordomo Moneo loses his footing along the tilted brass runner. "
            "Instead of clawing blindly at tearing steel, he looks up through falling rain toward the western rim—catching one unmistakable silhouette of Siona standing fierce and unbroken above the smoking gorge. "
            "Rapturous understanding blazes across his aging face; throwing wide both arms into the abyss, Moneo cries out with ringing joy: \"Siaynoq! I believe!\""
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_OtherMemory",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Answer Moneo's falling cry with a thunderous benediction so his spirit hears your pride before the waters close.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your great resonance catches Moneo in midair like a warm wind; he laughs aloud in radiant release, knowing his daughter fulfilled both rebel blood and the Golden Path.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "The rushing roar of canyon wind swallows half your blessing, leaving only a jagged echo bouncing off granite while Moneo tumbles downward through tearing clouds of rain.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Hearing the God Emperor bless a dying father's triumph drifts upward to Siona's ears on the cliff, piercing her fierce triumph with an unbearable shaft of grief.",
                        "next": "b4_a11_e22",
                    },
                ],
            },
            {
                "text": "Lunge your vestigial arm toward Moneo's sleeve even though you know neither iron nor flesh can hold him.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo's fingers brush yours for one electric heartbeat before slipping free; that final human touch tells him you never viewed him as merely another disposable steward.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Reaching outward wrenchingly tears your shoulder cartilage against the twisted bronze rail, missing Moneo's cloak by inches as he spins away into the white mist.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Your futile human reach breaks Moneo's serene detachment for half a breath, filling his falling eyes with sudden tender pity for the god left behind to burn.",
                        "next": "b4_a11_e20",
                    },
                ],
            },
            {
                "text": "Hold silent witness to Moneo's joyful plunge and seal his cry inside the living vaults of your memory.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You refuse to cheapen Moneo's purest instant with noise, engraving his outstretched arms and ringing shout permanently into the pearls of awareness about to flee your flesh.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Your stony silence feels cold even to yourself as the only servant who truly understood your burden vanishes into the foaming canyon without a parting word.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "In the echoing quiet after Moneo's shout, the distant Fish Speaker escort at the bridgehead collapses to their knees, mistaking his ecstatic death-cry for a divine miracle.",
                        "next": "b4_a11_e21",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Gather Moneo's shining final witness beside Stilgar and ancient Duncan inside your inner council.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "The ancestral choir swells in solemn Atreides salute as Moneo's ringing \"Siaynoq!\" joins thirty-five centuries of loyal water-oaths, turning free fall into fierce triumph.",
                        "next": "b4_a11_e20",
                    },
                    {
                        "text": "Opening Other Memory while plummeting through icy spray lets old Baron Harkonnen's mockery hiss briefly at the edges, demanding iron willpower to slam his door shut.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Welcoming Moneo into your timeless memory reveals a startling irony: the cautious bureaucrat died with more untamed Fremen ecstasy than any desert Museum priest alive.",
                        "next": "b4_a11_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e13",
        "title": "Hwi's Final Reach in Free Fall",
        "prose": (
            "\"To love a tyrant is to hold warm hands against a glacier knowing that spring will drown you both.\" "
            "—From the Ixian Ambassador's Cipher. "
            "Weightlessness seizes the broken royal cart as it tumbles clear of the sheared bridge girders into rain-lashed air. "
            "Instead of grasping at torn brass stanchions, Hwi Noree turns wholly toward your scorching gray cowl, pressing both bare palms against your human brow as river spray rushes upward like rising white smoke."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Meet Hwi's unclouded amber eyes in silence and refuse to blink away a single instant of her grace.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Time seems to hold its breath between your gaze and hers; Hwi's gentle smile outshines the crimson afterimage of the lasgun as the chasm walls race swiftly past.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Spinning steel debris slashes between you and tears Hwi's grip loose from your cowl, leaving only the vanishing warmth of her fingertips against your burning cheek.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Memorizing Hwi's face so fiercely in free fall stamps her gentle image deeper into your neural core than any battle, haunting every sandtrout pearl you are about to shed.",
                        "next": "b4_a11_e23",
                    },
                ],
            },
            {
                "text": "Curl your heavy neck inward to form a living cradle around Hwi's bay before impact.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your thick pre-worm crest arches smoothly over the fragile passenger frame, absorbing a tumbling bolt of bridge steel so Hwi remains unbruised during the plummeting silence.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Four tons of falling sandtrout flesh cannot cushion a mortal body against granite and floodwater; the desperate curl only twists the broken carriage deeper toward the boulders.",
                        "next": "b4_a11_e23",
                    },
                    {
                        "text": "Hwi sees your monumental, hopeless effort to save her and whispers softly that you were never the heartless worm the rebels needed you to be.",
                        "next": "b4_a11_e21",
                    },
                ],
            },
            {
                "text": "Cry out a blessing on Ix and humanity so Hwi dies knowing her creation broke no vital oath.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi's eyes brighten with quiet vindication through the rushing wind; she hears in your voice that Malky's cruel weapon became instead your truest final comfort.",
                        "next": "b4_a11_e23",
                    },
                    {
                        "text": "The deafening roar of rising rapids mangles your formal absolution, making your final speech sound tragically like an emperor lecturing even while falling into death.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Blessing Ix in your dying breath confirms to the listening ancestors that the mechanical no-rooms will endure alongside Siona's blood to blind every future hunter-seeker.",
                        "next": "b4_a11_e22",
                    },
                ],
            },
            {
                "text": "[VOICE] Weave a tender Bene Gesserit lullaby cadence across the roar of wind to quiet Hwi's shock.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your harmonic whisper bypasses raw terror and stills Hwi's racing heart into luminous serenity, wrapping her last conscious heartbeat in gentle warmth instead of choking panic.",
                        "next": "b4_a11_e21",
                    },
                    {
                        "text": "Hwi catches the faint Sisterhood compulsion beneath your kindness and shakes her head gently, wanting to face the rushing river beside you with her own uncompelled courage.",
                        "next": "b4_a11_e23",
                    },
                    {
                        "text": "Using the ancient Voice purely for mercy rather than dominion brings a sudden startled hush to Lady Jessica's distant echo inside your bloodline as the river rises.",
                        "next": "b4_a11_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e14",
        "title": "Duncan's Cry Above the Ledge",
        "prose": (
            "From the rain-slick limestone shoulder above the gorge, Duncan Idaho watches the royal cart spin end-over-end down through the torn suspension web—and sees Hwi Noree's crimson cloak trailing inside the shattered bay. "
            "A raw cry of fury rips from the ghola's throat as he lunges toward Nayla's smoking lasgun, his hand flashing for a blade. "
            "Siona catches his forearm with wiry desert strength, locking eyes with the grieving swordmaster while the falling cart hurtles toward the foaming rocks."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Let your falling roar carry no hatred upward so Duncan must reckon honestly with Siona's choice.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Above the mist, your refusal to curse them leaves Duncan staring grimly into Siona's unblinking eyes, forcing both rebels to bear the full gravity of what freedom costs.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Duncan misreads your eerie calm during the fall as monstrous indifference to Hwi's death, wrenching free of Siona's grip to race recklessly down the wet cliff trail.",
                        "next": "b4_a11_e23",
                    },
                    {
                        "text": "Siona's icy steadiness as she holds Duncan back reveals the hard Atreides metal you forged inside her—the exact ruthlessness required to inherit a shattered empire.",
                        "next": "b4_a11_e24",
                    },
                ],
            },
            {
                "text": "Twist your immense body midair so Duncan sees your desperate attempt to shield Hwi's compartment.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even through slashing rain, the swordmaster recognizes an old warrior's instinctive shelter over a beloved companion, softening his blind rage into stunned, aching grief.",
                        "next": "b4_a11_e23",
                    },
                    {
                        "text": "Your midair twist turns the cart broadside against the wind, tearing off a loose bronze plate that flashes past Hwi's bay before tumbling toward the cataract.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Witnessing your human tenderness for Hwi breaks something ancient inside Duncan's hatred, preparing him reluctantly to listen to your final words beside the gravel bank.",
                        "next": "b4_a11_e22",
                    },
                ],
            },
            {
                "text": "Call Duncan's oldest Caladan title across the chasm wind to wake the loyal guardian beneath the rebel.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ancient honorific cuts cleanly through storm roar and gunsmoke; Duncan freezes for one jagged breath as thirty-five centuries of Atreides oath flare alive inside his chest.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Duncan snarls furiously back at the falling air, rejecting every ancient bond that bound generations of his cloned flesh to serve a god-worm's cruel experiments.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Hearing you address Duncan as an equal warrior rather than a tame stallion startles Siona, reminding her that she will need this furious man's loyalty tomorrow.",
                        "next": "b4_a11_e23",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Channel prana-bindu breath control during the plunge to keep your mind razor-clear for the riverbank reckoning.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Metabolic discipline slows the panic-surge in your vast bloodstream, conserving every crucial ounce of lucidity so you can outlast the boiling river and confront Duncan ashore.",
                        "next": "b4_a11_e22",
                    },
                    {
                        "text": "Forcing cool neural order against the screaming terror of your pre-worm nerve clusters sends white-hot cramps rippling down your flanks moments before water strikes.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Your serene poise while plummeting two hundred meters strips away Siona's lingering hope that your death will be quick, easy, or silent before she reaches the water.",
                        "next": "b4_a11_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e15",
        "title": "The Worm Awakens in Midair",
        "prose": (
            "Halfway down the sheer granite drop, the ancient desert beast coiled beneath your human intellect rebels violently against weightless mist. "
            "Every ribbed segment along your seven-meter frame convulses in primal terror of the roaring white water rushing up to swallow you. "
            "Your vast muscles thrash instinctively as though swimming through deep dry erg, cracking the warped Ixian chassis ribs apart while droplets already sear pale trails of blue smoke along your hide."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Ancestral_Self",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_chani",
        "options": [
            {
                "text": "Clamp Harum's iron ego over the thrashing beast so you meet the river as a man rather than a blind worm.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Human sovereignty reasserts command over four tons of terrified biology; your violent spasms settle into resolute stillness, letting you keep clear awareness through the coming agony.",
                        "next": "b4_a11_e23",
                    },
                    {
                        "text": "Fighting the Worm's survival reflex mid-plunge drains precious strength from your vestigial arms, leaving your exposed cowl completely unguarded against flying granite spray.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Subduing the ancient desert predator so cleanly surprises even Chani's quiet whisper inside your blood, affirming that her son never truly vanished beneath the scales.",
                        "next": "b4_a11_e17",
                    },
                ],
            },
            {
                "text": "Unleash the colossal pre-worm strength to smash clean out of the entangling Ixian steel frame.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Riveted brass and steel bars snap like dry desert reeds under your explosive surge, freeing your immense length from the sinking metal coffin before it hits the rapids.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Tearing loose from the armored cradle shreds three pale scales along your belly, opening raw membranes directly to the freezing spray blasting up from the gorge.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "The monstrous spectacle of your bare ribbed bulk bursting out of smashed armor makes distant Fish Speakers scream in awe, seeding fresh legends even as you fall.",
                        "next": "b4_a11_e23",
                    },
                ],
            },
            {
                "text": "Surrender partway to the Worm's ancient rhythm and let Shai-Hulud's fury guide your orientation toward shore.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Desert-born balance twists your colossal spine smoothly through the storm air, angling your heavy tail away from the deepest whirlpool toward the eastern gravel shoal.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "Letting the beast rise clouds your speech centers with raw spice-rage, reducing your thoughts for several harrowing seconds to pure burning hatred of water and damp stone.",
                        "next": "b4_a11_e23",
                    },
                    {
                        "text": "In that brief instant of pure Maker instinct, you taste the distant dry dust of the Sareer on the high wind and know your sandtrout already smell home.",
                        "next": "b4_a11_e24",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Ride the surge of your own terrified pre-worm flesh as Stilgar once rode storm-angered Makers.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Old Fremen mastery turns internal terror into sheer kinetic grace; you steer your own thrashing length cleanly through falling spray, aligning your head to survive the impact.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "Even the finest sandrider cannot hook air; your straining dorsal segments buckle painfully as the rushing canyon wind whips your tail toward a jagged ledge.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Riding your own monstrous body down into the lethal cataract closes the final circle of Muad'Dib's desert legacy—the last Maker choosing how its water returns to earth.",
                        "next": "b4_a11_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e16",
        "title": "Nayla's Ecstasy on the Smoking Rim",
        "prose": (
            "Rain hisses angrily off the superheated barrel of the military lasgun as Fish Speaker Nayla sinks slowly to her knees upon the wet limestone ledge. "
            "Her strong hands shake not with guilt but with shattering devotional rapture. "
            "Below her, the shattered bridge sways over a rising column of blue-white vapor—proof that she obeyed her God Emperor's sacred injunction to obey Siona Atreides in everything, even unto slaying God Himself."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Recognize in Nayla's ecstatic collapse the exact sickness of absolute worship your death must cure forever.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Clarity cuts cleanly through the rushing wind; seeing fanaticism destroy its own idol validates thirty-five centuries of harsh pedagogy meant to inoculate humanity against messiahs.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "A bitter pang of responsibility pierces your detachment as you recall shaping Nayla's obedient devotion yourself, turning a loyal human soul into an unwitting execution machine.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "High on the ledge, Siona recoils from Nayla's glowing tears in sudden revulsion, swearing silently never to build another priesthood atop the wreckage of your throne.",
                        "next": "b4_a11_e18",
                    },
                ],
            },
            {
                "text": "Let Duncan's raw fury confront Nayla's rapture while you brace for the freezing shock of the cataract.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Leaving the rebels to reckon with their pious assassin strips away any lingering illusion of clean revolution, confronting Duncan and Siona with the monstrous obedience they used.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "Bloodshed flares swiftly above the gorge as Duncan lunges at the kneeling zealot, turning your carefully orchestrated transition into a chaotic brawl beside the slick precipice.",
                        "next": "b4_a11_e18",
                    },
                    {
                        "text": "Nayla's serene readiness to die smiling beneath Duncan's raised lasgun reveals how completely your own final test broke the Fish Speakers' ancient spell over the imperium.",
                        "next": "b4_a11_e24",
                    },
                ],
            },
            {
                "text": "Trace how swiftly news of this bridge will shatter Fish Speaker garrisons across a million quiet worlds.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Already you see the great famine-times and breathless voyages breaking open once the immobile peace ends—billions pouring beyond reach of any single empire or oracle.",
                        "next": "b4_a11_e18",
                    },
                    {
                        "text": "The sheer bloody scale of the coming collapse weighs heavily on your chest as freezing mist engulfs you, demanding iron nerve not to regret unleashing the flood.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Ironically, the Fish Speaker commanders will argue for centuries whether Nayla committed ultimate heresy or the holiest sacrament—splintering their own church before it can freeze humanity again.",
                        "next": "b4_a11_e17",
                    },
                ],
            },
            {
                "text": "[MENTAT] Compute the cascading collapse of imperial logistics the instant Nayla's beam severs your peace.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "In half a heartbeat your analytical core tallies Guild spice reserves, Ixian no-ship drives, and Siona's bloodline—confirming every variable stands locked for an unstoppable human Scattering.",
                        "next": "b4_a11_e17",
                    },
                    {
                        "text": "Cold Mentat arithmetic stalls briefly on one unmeasurable variable: whether Duncan and Siona will survive their own grief long enough to steady the first turbulent years.",
                        "next": "b4_a11_e24",
                    },
                    {
                        "text": "Your lightning calculation exposes one hidden bonus: the Bene Gesserit will spend centuries chasing your buried Dar-es-Balat journals, inadvertently preserving your harsh warning inside their own archives.",
                        "next": "b4_a11_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e17",
        "title": "Impact in the White Throat of the River",
        "prose": (
            "\"Water is our oldest lover and our deadliest poison; at the end it took back everything the desert ever lent me.\" "
            "—The Stolen Journals, Final Crystal. "
            "Your shattered Ixian cart strikes the swollen Idaho River with the concussive boom of a falling cliff, splitting wide against submerged granite ledges. "
            "Glacial floodwater pours unimpeded across your torn cradle. "
            "Instantly an explosive geyser of blinding blue-white vapor erupts across the canyon floor, choking the gorge with sharp cinnamon-chemical steam as lethal current closes over your boiling hide."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Drive your blistering ventral rings downward against submerged gravel to keep from being swept downstream.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even through blinding chemical fire, your massive ribbed flank hooks a granite river-shelf and holds fast against the roaring cataract, anchoring your body within reach of shore.",
                        "next": "b4_a12_e01",
                    },
                    {
                        "text": "Scraping over razor-sharp riverbed slate rips wide seams across your blistering sandtrout membranes, sending fresh fountains of hissing blue smoke curling wildly through the cold torrent.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "Holding steady against the flood lets the boiling plume mark your exact bend for Siona and Duncan descending through the mist, guaranteeing your final dialogue will happen.",
                        "next": "b4_a12_e03",
                    },
                ],
            },
            {
                "text": "Raise your scalding human face above the churning white foam to draw one clean breath of rain air.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your gray cowl bursts above the foaming eddies wreathed in incandescent vapor, filling your scorching lungs with cold pine-scented air while the river hisses furiously below.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "Rising clear exposes your bruised chest to driving rain and swirling caustic steam, wringing an involuntary hoarse cry that echoes strangely off the wet canyon walls.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "Looking backward through parting vapor catches one broken bronze panel spinning away downstream—silent testimony that neither Moneo nor Hwi survived the shattering strike.",
                        "next": "b4_a12_e01",
                    },
                ],
            },
            {
                "text": "Let the rushing river wash away the shattered brass harness so only living flesh meets the end.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Twisted Ixian armor peels away into the boiling white current, stripping away every imperial ornament until nothing remains in the steaming gorge except the dying sandworm-king.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "Shedding the protective metal frame exposes your soft underside directly to tumbling river boulders, battering your melting segments brutally as you roll toward shallow eddies.",
                        "next": "b4_a12_e01",
                    },
                    {
                        "text": "Watching three millennia of gilded machinery sink beneath cold foam brings an eerie, quiet lightness to your chest—no throne left to guard, no procession left to endure.",
                        "next": "b4_a12_e02",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Channel deep desert water-discipline to endure the toxic flood without surrendering consciousness.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Ancient Fremen austerity hardens your awareness into bright desert glass inside the boiling blue cloud, letting you ride the savage current deliberately toward the quieter east shoal.",
                        "next": "b4_a12_e01",
                    },
                    {
                        "text": "Resisting the water-poison taxes every nerve to breaking, sending blinding flashes of white desert heat flaring across your vision while steam scalds your blistering ribs.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "Even as your skin boils away into blue smoke, your disciplined stillness signals thousands of sandtrout along your spine exactly when to break free toward dry rock.",
                        "next": "b4_a12_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e18",
        "title": "Blue Smoke Boiling From Living Flesh",
        "prose": (
            "Glacial river water—the oldest lethal venom of Shai-Hulud—eats straight through your ruptured sandtrout membranes. "
            "Violent chemical reaction blisters along every pale dorsal ring, turning living flesh to seething white froth and sending towering plumes of acrid blue smoke rolling skyward between the dark granite walls. "
            "The smell of burning melange and scorched ozone saturates the gorge while agony unlike anything suffered in thirty-five centuries hammers at the walls of your ancient mind."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Weirding",
        "npc": "char_hwi",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Breathe slowly through the roaring chemical fire and refuse to let pain erase Hwi's last smile.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Holding Hwi's gentle face like a cool jewel inside the furnace steadies your hammering pulse, keeping human lucidity intact while blue vapor coils wildly off your flanks.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "A fresh surge of freezing rapids crashes directly across your blistering chest, drowning her quiet image beneath a white wave of searing chemical torment.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "Enduring the melting heat purely to remember one mortal woman reveals to Stilgar's old ghost inside you that even a desert god dies for love at last.",
                        "next": "b4_a12_e04",
                    },
                ],
            },
            {
                "text": "Thrash violently out of the deepest foaming channel toward the glistening black boulders near shore.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Colossal tail-strokes heave your steaming bulk half out of the deadly torrent, slamming your smoking belly onto slick wet gravel where the boiling slows to steady hiss.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "Flailing against submerged granite knocks loose huge sloughing sheets of scorched hide, painting the swirling current milky blue while draining your final muscular reserves.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "The violent thrashing churns up such a towering pillar of incandescent spice-smoke that even villages miles downriver look up knowing the God Emperor is burning.",
                        "next": "b4_a12_e02",
                    },
                ],
            },
            {
                "text": "Recite the Litany Against Fear silently inside the roaring steam to lock every nerve against delirium.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ancient Bene Gesserit words older than the Empire flow through your scalded skull, carving a calm island of sharp focus where blue chemical fire cannot reach.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "Halfway through the ancient prayer, the boiling agony beneath your ribs tears your concentration ragged, proving even Sisterhood training meets its match in water-venom.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "Whispering the Litany inside a melting sandworm body carries savage historical irony—using Jessica's earliest Caladan gift to survive the death of her own grandson's reign.",
                        "next": "b4_a12_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Partition your prana-bindu pain receptors nerve by nerve so boiling flesh cannot silence your final counsel.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Master-level neural control walls off the screaming skin-signals along your lower segments, leaving your eyes clear and your voice steady amid curling ribbons of blue smoke.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "Severing pain feedback momentarily numbs your tail muscles as well, letting the rushing eddy spin your smoking frame sideways against a jutting ledge of sharp basalt.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "Watching a burning god hold absolute serene mastery over his melting flesh leaves approaching shadows along the ridge trembling with awe before they even step onto the stones.",
                        "next": "b4_a12_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e19",
        "title": "Silence in the Crushed Bay",
        "prose": (
            "Through swirling curtains of acrid blue steam and churning river foam, your rolling bulk drifts briefly past the crushed brass wreckage of the royal cart's passenger bay. "
            "Cold water washes gently over torn crimson silk and shattered Ixian glass. "
            "Hwi Noree and Majordomo Moneo lie finally beyond the reach of empires, traps, or prophecies—one taken in unmarred grace, the other wearing the faint triumphant ghost of his falling smile."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Give silent Fremen water of grief inside your boiling throat for both Hwi and faithful Moneo.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Old desert reverence softens the roaring cataract around you; honoring their water in silence transforms senseless wreckage into a sacred farewell worthy of Sietch Tabr.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "Grief hits harder than the scalding current, nearly loosening your hold on the submerged shale as fresh eddies drag the crushed carriage panels downstream out of sight.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "Weeping for a servant and an Ixian bride inside a boiling river breaks the last cold shell of godhood, leaving only an aching human son crawling toward shore.",
                        "next": "b4_a12_e05",
                    },
                ],
            },
            {
                "text": "Turn your scorched eyes swiftly toward the dry riverbank so sorrow cannot blunt your final duty.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You seal your mourning behind iron Atreides resolve, focusing every remaining contraction on reaching the pebble bank where Siona must hear the final truth of the desert.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "Looking away so brusquely from Hwi's torn silk leaves a hollow, metallic coldness inside your chest that hurts sharper than the blue chemical flame on your flanks.",
                        "next": "b4_a12_e05",
                    },
                    {
                        "text": "Yet even as you force your gaze shoreward, one stray shred of crimson ambassadorial wool snags across your vestigial wrist, refusing to let you leave her behind.",
                        "next": "b4_a12_e03",
                    },
                ],
            },
            {
                "text": "Whisper Moneo's final cry aloud to the swirling mist so his devotion echoes over the broken steel.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your hoarse \"Siaynoq\" curls through the glowing blue vapor like desert incense, honoring the quiet steward who finally understood why his own daughter had to kill his Lord.",
                        "next": "b4_a12_e05",
                    },
                    {
                        "text": "Your steaming throat cracks painfully around the sacred syllable, dissolving into a raw cough of spiced vapor as cold spray lashes across your bruised cheeks.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "The whispered word carries up the wet gorge wall straight to Siona's ears as she scrambles down the scree, halting her stride with sudden piercing recognition of her father.",
                        "next": "b4_a12_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Anchor Hwi's compassion and Moneo's courage inside the deepest pearl of awareness before your body dissolves.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "With fierce precision you impress their living warmth onto the parting cellular chorus, ensuring that every future sandworm reborn on Rakis will carry their gentle human dream.",
                        "next": "b4_a12_e03",
                    },
                    {
                        "text": "Weaving fresh mortal memories into an ancient swarm amid boiling water strains your failing ego dangerously, flooding your sight with overlapping flashes of ten thousand lost funerals.",
                        "next": "b4_a12_e05",
                    },
                    {
                        "text": "Embedding Hwi and Moneo inside the endless dream of Shai-Hulud ensures that long after empires forget your laws, the returning desert itself will still remember mercy.",
                        "next": "b4_a12_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e20",
        "title": "The First Sandtrout Flee the Poison",
        "prose": (
            "Across your blistered silver flanks, a frantic rustling begins beneath the roaring hiss of boiling steam. "
            "Sensing lethal immersion, hundreds of individual sandtrout sever their three-thousand-five-hundred-year symbiosis in explosive survival instinct. "
            "Peeling loose like pale translucent leaves from your melting segments, they drop onto the slick riverside stones and skitter rapidly uphill away from the water—each tiny vector carrying an indelible pearl of your awareness toward dry desert soil."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Release the fleeing sandtrout willingly so Rakis may dry again and awaken the cycle of giant worms.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "You loose your ancient biological grip across every scalded rib; silvery ribbons pour freely toward the dry upper ledges, bearing the seed of Arrakis's resurrection inside their flesh.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "Letting so many membranes peel off at once leaves raw pale nerve-tissue naked to the cold river spray, sending another blinding shockwave of blue smoke roaring off your spine.",
                        "next": "b4_a12_e05",
                    },
                    {
                        "text": "Each departing vector takes a sliver of your vast burden with it, leaving you strangely lighter—already feeling the distant arid wind of the Sareer calling them home.",
                        "next": "b4_a12_e06",
                    },
                ],
            },
            {
                "text": "Hold the last ring of sandtrout tightly around your chest long enough to reach shore alive.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your fierce biological command pins the inner symbiotic sheath tight around your failing lungs, preserving enough breath and voice to speak plainly when Siona reaches the gravel.",
                        "next": "b4_a12_e05",
                    },
                    {
                        "text": "Forcing terrified sandtrout to stay trapped against boiling water provokes violent stinging spasms along your torso as hundreds die in white foam before breaking free.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Clinging to your final remnant of armor reveals how desperately you still desire one last human conversation before dissolving into endless dream.",
                        "next": "b4_a12_e04",
                    },
                ],
            },
            {
                "text": "Watch the silvery creatures vanish into dry rock crevices and smile at the coming death of green Rakis.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Centuries of soft forests and tamed rivers are already doomed; the fleeing sandtrout will drink the moisture down into deep subterranean locks until Shai-Hulud rules the erg again.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Your grim triumph over the lush green valleys tastes unexpectedly hollow as you remember Hwi's gentle love for damp cedar shade and quiet orchard streams.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "Siona's scouts along the upper embankment stare in bewilderment at pale undulating ribbons streaming past their boots, mistaking the planet's ecological rebirth for harmless river eels.",
                        "next": "b4_a12_e05",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Direct the fleeing sandtrout swarm instinctively toward the dry high fissures leading back to the Sareer.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "A silent pheromone pulse ripples cleanly along your melting flanks, steering ten thousand escaping vectors away from wet lowlands directly toward the arid high clefts above the gorge.",
                        "next": "b4_a12_e04",
                    },
                    {
                        "text": "Broadcasting that final ecological command exhausts the last spice-charged marrow in your spine, leaving your smoking head sagging heavily onto the slick river stones.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Guided by your last sandrider instinct, the fleeing pearls of awareness move in coordinated waves—guaranteeing the new worms will awaken smarter, wilder, and forever free of cages.",
                        "next": "b4_a12_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e21",
        "title": "Scree and Spray Along the Gorge Trail",
        "prose": (
            "Above the churning blue-veiled bend, Duncan Idaho and Siona Atreides slide rapidly down a rain-slick trail of loose basalt scree toward the water's edge. "
            "Sharp cinnamon-acid vapor drifts up across their faces, stinging their eyes and coating their wet cloaks in ghostly spice dust. "
            "High behind them, severed bridge cables still swing like black pendulums through the storm mist while the swordmaster grips a naked lasgun, torn between grief and fierce disbelief."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Lie wholly motionless amid the swirling blue vapor until Duncan and Siona step onto the slick stones.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your monumental stillness calms Duncan's trigger-finger as he emerges from the smoke, allowing both conquerors to approach without fear of one last monstrous lash.",
                        "next": "b4_a12_e05",
                    },
                    {
                        "text": "Mistaking your quiet sprawl for death, Siona shouts triumphantly across the roar of water, only to flinch backward when blue smoke curls steadily from your breathing cowl.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Watching Duncan's boots slip across the wet shale reminds you how fragile these new stewards truly are—yet fragility is precisely what keeps humanity alive.",
                        "next": "b4_a12_e07",
                    },
                ],
            },
            {
                "text": "Call upward through the spiced mist so Siona hears that the Tyrant still waits to speak.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your deep cracked voice climbs cleanly through the chemical haze; Siona halts Duncan's raised barrel with her palm and leads him steadily down toward your smoking gravel ledge.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Hearing your living thunder erupt from a melting ruin fills Duncan with sudden fresh dread, driving him to sprint ahead with weapon leveled at your scalded cowl.",
                        "next": "b4_a12_e07",
                    },
                    {
                        "text": "Your unmistakable calm amid boiling blue vapor alerts Siona that she has won your body without breaking your design—deepening both her defiance and her curiosity.",
                        "next": "b4_a12_e05",
                    },
                ],
            },
            {
                "text": "Let the drifting blue spice-smoke wash over the descending pair to test Siona's desert steadiness.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona breathes the bitter melange haze without flinching, tying her wet scarf smoothly across her mouth like an old Fremen scout born to the deep erg.",
                        "next": "b4_a12_e07",
                    },
                    {
                        "text": "The acrid vapor makes Duncan cough violently on the slick basalt trail, nearly sending him tumbling down into the freezing spray beside the jagged riverbank boulders.",
                        "next": "b4_a12_e05",
                    },
                    {
                        "text": "Inhaling your dying chemical breath leaves a faint shimmer of spice awareness along Siona's temple—not enough to snare her in prescience, yet enough to recall the Sareer.",
                        "next": "b4_a12_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e22",
        "title": "Shattering the Last Prescient Cage",
        "prose": (
            "\"Only when an oracle goes joyfully blind can the human race step safely beyond the edge of the map.\" "
            "—From the Sayings of Leto II. "
            "Inside the roaring chemical furnace of your boiling flesh, your ancient spice-trance flares one final blinding time across the galaxy. "
            "Every familiar gilded lane of imperial stasis dissolves into swirling white storm—and directly ahead, where Siona Atreides descends through the river mist, stretches an exhilarating, unmapped darkness that neither you nor any future prophet will ever cage."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Laugh softly into the hissing blue steam and welcome the blessed darkness beyond Siona's footsteps.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "True relief washes cooler than rain across your blistered brow; for the first instant in thirty-five centuries, tomorrow holds genuine surprise beyond any calculation.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Your ragged laughter rattles painfully through scorched ribs, startling the wild river birds into flight while the ancient tyrant-habit inside you flinches at utter blindness.",
                        "next": "b4_a12_e07",
                    },
                    {
                        "text": "Welcoming your own oracular blindness breaks the last invisible chain binding Paul Muad'Dib's tragic legacy—proving the son dared finish what the father walked away from.",
                        "next": "b4_a12_e08",
                    },
                ],
            },
            {
                "text": "Strain your failing spice-sight one last heartbeat to confirm no hidden predator still hunts humanity.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "At the farthest horizon of your fading vision, the mechanical hunter-seekers of Kralizec whirl blind and starving—unable to track Siona's wild descendants across open stars.",
                        "next": "b4_a12_e07",
                    },
                    {
                        "text": "Pushing burned optic nerves against the Siona-shield ignites white migraines inside your skull, dimming the wet river stones into spinning smears of silver and ash.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "Even your final cautious glance confirms a humbling truth: humanity's survival no longer depends on your vigilance, only on their stubborn refusal to stand still again.",
                        "next": "b4_a12_e06",
                    },
                ],
            },
            {
                "text": "Sever the spice-trance deliberately with your own willpower so you meet Siona strictly with mortal eyes.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The glittering web of probabilities folds shut like an ancient book; left solely with wet air, burning pain, and rushing water, you feel astonishingly, vividly alive.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "Closing the oracle eye after three millennia triggers a dizzy wave of sudden claustrophobia, making the granite gorge walls feel painfully close around your smoking cowl.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Choosing blindness voluntarily removes the last barrier between Tyrant and rebel, allowing you to see Siona not as a genetic triumph but as a fierce grieving girl.",
                        "next": "b4_a12_e07",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Release the final golden thread of prophecy into the open storm so no future oracle can splice it.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "You unknot the great imperial nexus you sustained for thirty-five hundred years; futures explode outward like wind-borne spores across a billion unseen suns beyond any tracker's reach.",
                        "next": "b4_a12_e06",
                    },
                    {
                        "text": "Unraveling so vast a temporal anchor sends a violent shudder down your smoking spine, tossing spray across the gravel as your voice drops to a dry rasp.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "In the instant your prescient monopoly shatters, every Guild Steersman orbiting distant worlds cries out inside his spice-gas tank—suddenly forced to build Ixian machines or perish.",
                        "next": "b4_a12_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e23",
        "title": "Voices Rising Through the Steam",
        "prose": (
            "As freezing river spray erodes the neural boundaries that Harum's ancient treaty held intact for three millennia, the vast ancestral chorus swells behind your scorched eyes. "
            "Paul Muad'Dib speaks in hushed regret beside Chani's fierce desert pride; Stilgar murmurs water-blessings while Lady Jessica weighs the Sisterhood's startled future. "
            "Amid the blue-white steam curling off your dissolving hide, ten thousand ghosts crowd forward to shape the final words you will grant Duncan and Siona."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Quiet the clamoring ancestors with gentle authority and choose your final words solely as Leto.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The ancient council bows gracefully back into warm stillness; Paul, Chani, and Jessica yield the last breath strictly to the boy who bore the sandtrout alone.",
                        "next": "b4_a12_e07",
                    },
                    {
                        "text": "Silencing ten thousand panicked lifetimes drains precious mental steadiness, leaving jagged ringing echoes behind your ears as heavy boots crunch closer over wet gravel.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "Standing alone as Leto in your final minutes heals the deepest wound of the pre-born—proving neither Abomination nor ancestral glory ever owned your soul.",
                        "next": "b4_a12_e01",
                    },
                ],
            },
            {
                "text": "Let Paul Muad'Dib's weary humility merge with your cadence so Duncan hears an old friend's forgiveness.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your father's sorrowful warmth softens your burning throat, preparing a tone that will pierce straight through Duncan Idaho's ghola rage to the faithful swordmaster beneath.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "Inviting Muad'Dib forward wakes bitter grief over Chani and the ancient Jihad, threatening to drown your hard-won peace beneath your father's unfinished remorse.",
                        "next": "b4_a12_e01",
                    },
                    {
                        "text": "Even Lady Jessica's distant echo softens inside the mist, recognizing at long last that father and son are reconciled beside a freezing river neither wanted.",
                        "next": "b4_a12_e07",
                    },
                ],
            },
            {
                "text": "Draw on Lady Jessica's cool Bene Gesserit poise to leave Siona a razor-sharp parting riddle.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sisterhood discipline sharpens your fading breath into crisp political clarity, framing a parting truth about Dar-es-Balat and the worms that Siona can never easily forget.",
                        "next": "b4_a12_e01",
                    },
                    {
                        "text": "Too much cold Bene Gesserit calculation risks alienating Siona at the decisive instant, making your dying counsel sound like one final manipulative trap from the Tyrant.",
                        "next": "b4_a12_e07",
                    },
                    {
                        "text": "Jessica's ancestral voice murmurs dryly inside your steam-veiled mind that the Sisterhood will inevitably scramble for your journals—and learn humility far too late.",
                        "next": "b4_a12_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a11_e24",
        "title": "Crawling Toward the Wet Gravel Shoal",
        "prose": (
            "With one shredded vestigial flipper and the agonizing final contractions of your melting dorsal rings, you heave your smoking seven-meter frame out of the foaming midstream rapids onto a slick shingle shoal. "
            "Cold rain still hisses along your breached flanks in lazy coils of blue-white vapor while pale sandtrout streak uphill across dark pebbles toward dry brush. "
            "Through the parting mist, boots grate sharply upon wet gravel—Siona Atreides and Duncan Idaho have arrived for the last words of the God Emperor."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_DesertWay",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Settle your scorched cowl upright upon the wet shingle and greet your killers without bitterness.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Resting tall on the steaming pebbles grants your dying frame undeniable majesty; Siona stops three paces away, staring in hushed astonishment at the peace in your blue eyes.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "Holding your heavy head aloft wrings one last groan from your boiling chest, drawing Duncan's guarded stride forward with his lasgun still trembling slightly in the drizzle.",
                        "next": "b4_a12_e01",
                    },
                    {
                        "text": "Greeting them with serene dignity robs regicide of cheap gloating, forcing both victors to realize that the real burden of the Golden Path has just passed onto their shoulders.",
                        "next": "b4_a12_e02",
                    },
                ],
            },
            {
                "text": "Point your melting hand weakly toward the fleeing sandtrout so Siona witnesses the desert's return.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona follows your scarred gesture to the silvery ribbons vanishing into dry cliff crevices, her eyes widening slowly as she grasps that Shai-Hulud is returning to Rakis.",
                        "next": "b4_a12_e01",
                    },
                    {
                        "text": "Duncan steps fiercely across your line of sight, demanding first to know whether Hwi Noree died inside the shattered cart before he will listen to any desert prophecy.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "Showing Siona the escaping vectors seeds the first uneasy wonder inside her fierce heart—that every worm reborn on Arrakis will dream forever inside a pearl of your mind.",
                        "next": "b4_a12_e08",
                    },
                ],
            },
            {
                "text": "Speak softly of Dar-es-Balat and the buried journals waiting where no Fish Speaker can burn them.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your whispered clue about the buried ridulian crystals catches Siona's sharp curiosity immediately, anchoring your true testimony inside history before mythmakers rewrite your death.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "Siona snaps harshly through the wet mist that she wants no posthumous sermons from the Tyrant who drowned her father, even as Duncan quietly commits the name to memory.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "Entrusting the Dar-es-Balat secret to your own assassins guarantees the Stolen Journals will be unearthed by free hands rather than sealed away by nostalgic priests.",
                        "next": "b4_a12_e01",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Draw one deep breath of spiced river steam and command your failing heart to endure for your final testament.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Three thousand five hundred years of desert austerity answer your call one last time; the boiling blue smoke parts cleanly around your face as Siona kneels beside the shingle.",
                        "next": "b4_a12_e08",
                    },
                    {
                        "text": "Forcing your collapsing body to stay anchored above the edge of death costs the last pale scales along your collar, leaving blue mist streaming steadily across the pebbles.",
                        "next": "b4_a12_e02",
                    },
                    {
                        "text": "Enduring past all natural measure purely to hand humanity an unguarded future moves even grieving Duncan Idaho to lower his barrel and listen in stunned silence.",
                        "next": "b4_a12_e01",
                    },
                ],
            },
        ],
    },
]

