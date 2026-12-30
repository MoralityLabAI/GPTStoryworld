"""Book IV (God Emperor of Dune, 13,724 AG) — Arc 02: Duncan Ghola, Museum Fremen, Ixian Embassy & Siaynoq.

24 bespoke SweepWeave 0.1.9 encounters (b4_a02_e01 .. b4_a02_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a02_e01",
        "title": "The Cryo-Cradle of the Newest Duncan",
        "prose": (
            '"A ghola is never merely a resurrected man; he is an argument cast in warm flesh against the tyranny of time." — The Stolen Journals. '
            "Beneath the Citadel's lowest basalt vault, Tleilaxu seals hiss open in pale preservative mist. "
            "The newest Duncan Idaho blinks awake with the reflex stance of a Caladan swordmaster, his hand searching an empty hip for steel. "
            "Before him rises seven meters of silver-gray sandtrout segments, cinnamon breath, and a cowl-framed human face he last saw on a boy. "
            "Moneo braces beside the royal cart."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Greet him gently as an old Atreides retainer and name the three millennia that separate us.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan listens in stony silence as centuries settle onto his shoulders, his fists unclenching when your cadence mirrors Duke Leto's quiet command at Castle Caladan.",
                        "next": "b4_a02_e09",
                    },
                    {
                        "text": "He recoils from the damp smell of melange and worm-hide, snapping that no Atreides lord ever spoke from inside a monster's shell while demanding filial reverence.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "Duncan bows with brittle courtesy, yet Moneo catches his pupils measuring the cart's suspensor mounts and the distance to the vault's heavy bronze blast doors.",
                        "next": "b4_a02_e11",
                    },
                ],
            },
            {
                "text": "Command Moneo to hand him a practice blade immediately so his muscles remember loyalty before reason interferes.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Weight settles into Duncan's palm and muscle memory overrides panic; he salutes crisply, choosing familiar discipline over the vertiginous horror of a thirty-five-century exile.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "Moneo flinches as Duncan tests the dulled edge with narrowed eyes, muttering that a leash disguised as a sword still smells like Harkonnen captivity to him.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "The ghola spins the steel smoothly, disguising a subtle Tleilaxu wrist-check that proves his reflexes have been tuned sharper than any earlier incarnation remembered.",
                        "next": "b4_a02_e09",
                    },
                ],
            },
            {
                "text": "Demand he speak his last living memory so you can judge how deeply the tanks altered him.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan recalls Sardaukar smoke in a desert passage and Paul's narrow escape, his voice steadying as honest grief anchors his awakened mind inside your cavern.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "Anger flares across his sun-dark brow; he refuses to perform memories like a captive specimen while Moneo silently counts the pulse hammering at his throat.",
                        "next": "b4_a02_e09",
                    },
                    {
                        "text": "He recites the old death cleanly, yet an unbidden hesitation around Jessica's name betrays a planted gap where Tleilaxu breeders trimmed away inconvenient loyalties.",
                        "next": "b4_a02_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Speak to him in Paul's boyhood chuckle and Stilgar's dry rasp to bridge thirty-five hundred years.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears glaze Duncan's dark eyes at the impossible acoustic resurrection of his lost companions, softening his dread into stunned awe before the living archive of House Atreides.",
                        "next": "b4_a02_e09",
                    },
                    {
                        "text": "He covers his ears and shouts for you to stop parroting dead friends, convinced no sane ruler wears the voices of murdered loved ones like ceremonial armor.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "The ancestral timbre disarms his conscious guard while quietly waking a deeper dread in Moneo, who realizes how perilously close the Worm stands to human nostalgia.",
                        "next": "b4_a02_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e02",
        "title": "Audit of the Tleilaxu Bill of Lading",
        "prose": (
            "Before the ghola's pulse drops to normal, Moneo lays a waxed Bene Tleilax canister across your royal cart's brass lectern. "
            "Gray-robed couriers wait beside the lift alcove, their soft smiles concealing the patient malice of axolotl tank masters who have buried half a dozen previous Duncans with hidden triggers. "
            "Incense from their robes clashes against the raw cinnamon tang of your scales. "
            "Every contract with Tleilaxu flesh-merchants carries a knife folded inside its finest clauses."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Scrutinize every cellular purity seal and threaten to halve Tleilaxu spice allotments over any tampered reflex.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The lead envoy's bland mask cracks with genuine fear as your fingers trace the melange quota ledger, forcing an immediate disclosure of their mild longevity stabilizers.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "The courier bows low and reminds you with silken impudence that even a God Emperor requires fresh bloodlines if his own breeding stock grows thin.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "They surrender a decoy biochemical flaw to appease your wrath, while a quiet Face Dancer among their porters memorizes the vault's guard rotation for later.",
                        "next": "b4_a02_e12",
                    },
                ],
            },
            {
                "text": "Accept the shipment without protest so the Tleilaxu believe their latest stratagem has escaped your notice.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your serene dismissal unsettles the envoys more than thunder could; they retreat into the lift whispering that the Worm lets poisoned arrows fly solely to learn their arc.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "Moneo bristles at your deliberate negligence, warning beneath his breath that complacency over Tleilaxu biology nearly cost the throne two centuries before his own birth.",
                        "next": "b4_a02_e12",
                    },
                    {
                        "text": "Mistaking patience for waning vigilance, the Tleilaxu factor secretly signals an Ixian contact in Onn that the Citadel's biological screening has grown dangerously lax.",
                        "next": "b4_a02_e10",
                    },
                ],
            },
            {
                "text": "Order Fish Speaker physicians to draw Duncan's blood in full view of the envoys as warning.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Steel needles glint under amber lamps while Fish Speakers execute sterile protocols cleanly, showing the Tleilaxu delegation that religious devotion never dulls imperial diagnostics.",
                        "next": "b4_a02_e12",
                    },
                    {
                        "text": "Duncan yanks his forearm free in cold fury, snapping that treating him like quarantined livestock in front of flesh-peddlers is a poor way to rebuild trust.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "The blood sample reads spotless on imperial scanners, yet Moneo notices the Tleilaxu steward relaxing slightly—proof that whatever trap they built lives in conditioning, not serum.",
                        "next": "b4_a02_e11",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-index the courier's pulse drift against seven earlier ghola deliveries to expose their hidden metabolic edit.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "A rapid triangulation of blink intervals and ink density exposes a subtle nerve-acceleration graft; the Tleilaxu master pales and kneels, surrendering the full counter-cipher.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "Exposed before your court, the envoy hardens into fanatic pride and declares that faster nerves were gifted precisely so Duncan might survive your legendary temper.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "Your deduction unmasks the nerve upgrade cleanly, yet you withhold one chilling corollary from Moneo: the Tleilaxu upgraded Duncan to match a female rebel already loose outside.",
                        "next": "b4_a02_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e03",
        "title": "The Swordmaster's Missing Century",
        "prose": (
            "Duncan paces the broad limestone terrace outside your chamber, booting aside a scatter of dried desert sage brought in from the Sareer. "
            "He fires names like arrows: Duke Leto, Lady Jessica, Gurney Halleck, little Paul, Chani. "
            "Each answer drops heavier than desert slate—dust, legend, scripture, dust again. "
            "Your vast segmented body shifts with a dry rustle like parchment rubbing stone, and Moneo edges a pace nearer the alarm chime as the ghola's jaw locks."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Tell him the blunt truth that all whom he loved are ashes and only the Golden Path endures.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The brutal candor cuts clean like a crysknife; Duncan stops pacing, swallows grief without weeping, and asks what duty remains for a ghost in an alien century.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "He slams his palm against a limestone pillar until his knuckles bleed, accusing you of feeding House Atreides into an endless sacrificial furnace for immortal vanity.",
                        "next": "b4_a02_e12",
                    },
                    {
                        "text": "Duncan accepts the death of his era aloud, yet his sudden quiet tells Moneo he has already begun searching for someone living who still defies you.",
                        "next": "b4_a02_e13",
                    },
                ],
            },
            {
                "text": "Offer him private time in the Citadel's archival vaults to read the unvarnished histories of his friends.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hours among ridulian scrolls and faded holographs calm his trembling hands; knowing how Paul and Jessica chose their own ends restores his footing inside history.",
                        "next": "b4_a02_e12",
                    },
                    {
                        "text": "Duncan throws the crystal reels back onto Moneo's tray, sneering that sanitized imperial chronicles cannot be trusted when the Tyrant himself holds the stylus.",
                        "next": "b4_a02_e13",
                    },
                    {
                        "text": "He devours the old campaigns silently, secretly memorizing the geography of vanished sietches and buried water-locks that might still shelter conspirators against your peace.",
                        "next": "b4_a02_e11",
                    },
                ],
            },
            {
                "text": "Remind him sharply that he swore an unbroken sword-oath to the Atreides bloodline regardless of century.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Honor pulls his spine erect even against his revulsion; Duncan drops to one knee and swears fealty to the hawk crest rather than the gilded serpent beneath it.",
                        "next": "b4_a02_e13",
                    },
                    {
                        "text": "His laugh turns razor-edged as he reminds you that Atreides honor served human dignity, never a worm hoarding spice across a frightened galaxy.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "He speaks the ancient Caladan vow word for word, while deliberately omitting the clause forbidding a swordmaster from judging a mad lord unfit to reign.",
                        "next": "b4_a02_e12",
                    },
                ],
            },
            {
                "text": "[VOICE] Modulate your basso resonance to hush his panic and anchor his loyalty inside calm breath.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sub-audible harmonics soothe the adrenaline flooding his veins; Duncan exhales slowly, feeling the wild edge of temporal shock yield to focused soldierly composure.",
                        "next": "b4_a02_e11",
                    },
                    {
                        "text": "Having trained alongside Lady Jessica, Duncan recognizes the Bene Gesserit pitch instantly and snarls that bending his nerves with Voice proves how little you trust him.",
                        "next": "b4_a02_e12",
                    },
                    {
                        "text": "His body obeys the calming cadence at once, though the humiliated flicker behind his eyes convinces Moneo that compulsion has seeded a cold, patient vendetta.",
                        "next": "b4_a02_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e04",
        "title": "Rumor of the No-Globe on Ix",
        "prose": (
            "A dusty Fish Speaker dispatch rider delivers a platinum-cased cylinder scorched by orbital reentry. "
            "Inside lies a fragmentary report from your silent watchers on Ix: an underground sphere lined with null-fields where even your prescient sight slides off like rain on oiled stone. "
            "Within that blind cradle, Ixian technocrats guided by your bitter former confidant Malky have raised a woman named Hwi Noree. "
            "Her diplomatic shuttle is already braking into Rakis orbit."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Welcome the existence of an unseen sphere quietly, since humanity needs mechanical shields against future oracles.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo stares in startled comprehension as you smile at your own blindness; a universe hidden from prescient predators brings the Golden Path one step closer to harvest.",
                        "next": "b4_a02_e12",
                    },
                    {
                        "text": "Your majordomo pleads that permitting Ixian null-chambers invites unseeable assassins right into Onn Plaza before the genetic shield in Siona's line is ever tested.",
                        "next": "b4_a02_e13",
                    },
                    {
                        "text": "The courier notes your strange calm and carries word back to the Fish Speaker intelligence desk that the Tyrant no longer fears machines built in shadow.",
                        "next": "b4_a02_e14",
                    },
                ],
            },
            {
                "text": "Dispatch an immediate cipher demanding Ixian envoys surrender the no-globe's blueprints before landing clearance.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The orbital shuttle hesitates at high anchor while Ixian negotiators scramble to assemble appeasement schematics, acknowledging that imperial melange still buys their skyways.",
                        "next": "b4_a02_e13",
                    },
                    {
                        "text": "The Ixian envoy replies with icy diplomatic precision that sovereign research chambers lie outside the CHOAM spice covenant, daring you to shatter festival truce.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "Ix transmits plausible decoy diagrams within the hour, secretly confirming to Malky's agents that your oracle sight truly cannot pierce their buried sanctuary.",
                        "next": "b4_a02_e12",
                    },
                ],
            },
            {
                "text": "Have Moneo scrub every rumor of Malky's hand in Hwi Noree's birth before the court whispers.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo seals the courier logs swiftly, preserving serene ambiguity around the incoming ambassador so neither Fish Speakers nor Bene Gesserit guess her engineered purpose.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "Secrecy only whets palace gossip; junior scribes trade nervous glances over the burned cylinder, sensing for the first time that an Ixian gift rattled the Citadel.",
                        "next": "b4_a02_e12",
                    },
                    {
                        "text": "In sealing the file, Moneo glimpses an unredacted marginal note mentioning his own daughter's name alongside Ixian spice smuggling routes, chilling his loyal heart.",
                        "next": "b4_a02_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e05",
        "title": "Stilgar's Ghost Above the Green Plain",
        "prose": (
            '"We prayed for rain until water became our prison, and only then remembered that thirst had been our shield." — Sayings of the Museum Keepers. '
            "On the Citadel's high wind-parapet, cool mist lifts off canal locks, wheat fields, and willow groves stretching to the horizon. "
            "Only the walled yellow sliver of the Sareer remembers old Arrakis. "
            "Duncan grips the damp parapet stones, breathing green pollen with stunned disbelief, while inside your blood old Naib Stilgar mutters a dry lament for vanished dunes."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Fremen_Empire",
        "power": "Power_OtherMemory",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Explain how the greening broke Fremen provincialism while keeping your own body as the last living seed of Shai-Hulud.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan gazes down at the walled Sareer with reluctant gravity, grasping that you imprisoned the desert inside your own flesh so mankind could eventually be forced beyond it.",
                        "next": "b4_a02_e13",
                    },
                    {
                        "text": "He spits over the wet stone railing and tells you Liet-Kynes dreamed of a free garden, not one sterile preserve guarded by an immortal monarch's monopoly.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "Nodding grimly at the irrigation canals, Duncan quietly maps the broad river bridges below, noticing how lethal open water must be to your sandtrout hide.",
                        "next": "b4_a02_e15",
                    },
                ],
            },
            {
                "text": "Concede that you killed the wild worms deliberately to keep every Guild Navigator kneeling at your spice vaults.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ruthless honesty strips away priestly cant; Duncan respects a tyrant who admits the mechanics of his chokehold rather than hiding behind pious prophecies.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "Revulsion darkens the ghola's face as he compares your melange vaults to Baron Harkonnen's granaries, swearing that Stilgar would have cut his own throat before serving this.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "Behind Duncan's outrage, a cold tactical insight forms: whoever shatters your spice hoard or breaks your body will unchain the entire imperium in a single night.",
                        "next": "b4_a02_e13",
                    },
                ],
            },
            {
                "text": "Point across the emerald valley toward Onn and invite him to judge whether soft citizens are happier than desert fighters.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Watching farm-carts roll peacefully beneath cloudless skies without Sardaukar raids or blood-feuds, Duncan concedes bitterly that peace has a seductiveness harder to fight than armies.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "He shakes his head fiercely, declaring that fattened cattle look contented right up until the butcher's blade falls, and no Fremen ever mistook numbness for peace.",
                        "next": "b4_a02_e13",
                    },
                    {
                        "text": "Duncan smiles tightly and agrees the plains look tranquil, concealing how sharply he noticed the Fish Speaker watchtowers spaced every three kilometers along the canal roads.",
                        "next": "b4_a02_e14",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Let Stilgar's old sietch proverb flow through your tongue so Duncan hears the living desert inside you.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The forgotten Chakobsa cadence stops Duncan mid-breath; for one luminous second he recognizes Stilgar's stern tenderness preserved intact inside the God Emperor's vast stillness.",
                        "next": "b4_a02_e13",
                    },
                    {
                        "text": "Duncan steps back from the royal cart, shivering as he murmurs that a chorus of dead Fremen trapped behind your eyes sounds closer to Alia's madness than wisdom.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "Stilgar's idiom briefly disarms the ghola, yet inside your ancestral council the old Naib himself rebukes you for exploiting his memory to tame an Atreides swordmaster.",
                        "next": "b4_a02_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e06",
        "title": "Moneo's Ledger of Dead Duncans",
        "prose": (
            "Far below the sunny terraces, Moneo unlocks an iron reliquary containing thin ridulian plates etched with dates and causes of death. "
            "Dozen upon dozen of Duncan Idahos stare up in spare bureaucratic ink: assassinated by Face Dancers, crushed in the Worm's sudden fury, broken by grief, fallen in fruitless rebellion. "
            "Moneo's silver hair catches the cold glow-globe light as he pleads with you to lock this chronicle away from the newly awakened ghola's sight."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Keep the ledger sealed as Moneo begs, sparing this Duncan the crushing weight of his predecessors' graves.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo exhales with quiet gratitude and locks the reliquary, grateful that this incarnation may serve a few honest seasons before discovering how disposable his flesh has been.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "Even as he obeys, Moneo admits softly that secrets in the Citadel always leak through Fish Speaker whispers, and discovering the tally by rumor will cut twice as deep.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "You seal the iron chest while knowing a single Fish Speaker acolyte in the hallway already overheard your tally and carries a quiet seed of pity for Duncan.",
                        "next": "b4_a02_e16",
                    },
                ],
            },
            {
                "text": "Order Moneo to place the ledger openly in Duncan's quarters so he confronts his true station immediately.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows to your austere logic: only a Duncan tempered by the full horror of his predecessors can measure up to the crucible approaching in Siona's generation.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "Your majordomo warns tightly that showing a proud swordmaster his own graveyard guarantees mutiny before the Festival of Siaynoq even concludes its first drumbeat.",
                        "next": "b4_a02_e16",
                    },
                    {
                        "text": "Moneo delivers the ridulian plates as ordered, yet silently removes the entry describing the previous Duncan's last defiant words before crossing the ghola's threshold.",
                        "next": "b4_a02_e14",
                    },
                ],
            },
            {
                "text": "Test Moneo by asking why he still serves a ruler who has killed his dearest companion so many times.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo meets your ancient blue eyes without flinching, replying that once he saw the Golden Path in the Sareer he understood mercy can wear a predator's teeth.",
                        "next": "b4_a02_e16",
                    },
                    {
                        "text": "A tremor runs through Moneo's aging hands as he confesses that fear of the Worm's sudden rage keeps him upright long after mere ideology turns cold.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "He recites flawless devotion on cue, yet the faint tightening around his mouth reveals how fiercely he prays his rebellious daughter Siona never joins that iron ledger.",
                        "next": "b4_a02_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Calculate the exact recurrence interval between ghola rebellions to predict when this Duncan will snap.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Patterning forty-two entries reveals a tightening curve driven by faster Imperial stagnation; Moneo marvels as you isolate the exact festival provocations that accelerate mutiny.",
                        "next": "b4_a02_e14",
                    },
                    {
                        "text": "Moneo objects quietly that reducing a living man's conscience to actuarial intervals is precisely the arrogance that made the Ixians forge an invisible counterweight.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "Your computation flags an anomaly you keep to yourself: the rebellion curve peaks early whenever a Duncan encounters genuine human tenderness inside the Citadel.",
                        "next": "b4_a02_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e07",
        "title": "Landing of the Ixian Embassage at Onn",
        "prose": (
            "Far across the gleaming festival plazas of Onn, a needle-slender Ixian diplomat craft settles onto dark basalt aprons without kicking up a single pebble of dust. "
            "Through polished optical relays from the Citadel tower, you watch the hatch part onto bright noon air. "
            "Escorted by stiff technocrats in silver-piped gray, Hwi Noree steps onto Rakis soil and raises her eyes directly toward your distant limestone spire. "
            "For the first time in centuries, your prescient threads ripple around a blank white spark."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_hwi",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Grant the Ixian embassy full ceremonial honors and summon Hwi Noree directly to the Citadel before evening.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your swift hospitality disarms the tense Ixian escort; Hwi accepts the gilded litter with poised serenity, eager to behold the living man behind three millennia of legend.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "Fish Speaker security commanders grumble over the hasty clearance, insisting no visitor born inside a hidden machine should cross the Citadel drawbridge unsearched.",
                        "next": "b4_a02_e16",
                    },
                    {
                        "text": "The senior Ixian attaché bows smoothly while covertly activating a micro-telemetry bead inside his collar, delighted to test how quickly your curiosity overrides caution.",
                        "next": "b4_a02_e09",
                    },
                ],
            },
            {
                "text": "Delay her audience in Onn's guest quarter so she first witnesses the Museum Fremen and Fish Speaker devotion.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi walks the sun-warmed colonnades of Onn with attentive grace, observing pilgrims and guards alike with a compassionate quiet that wins even wary Fish Speakers.",
                        "next": "b4_a02_e16",
                    },
                    {
                        "text": "The Ixian technocrats bristle at the studied delay, reading the snub as a warning that the God Emperor intends to humiliate their embassy during Siaynoq.",
                        "next": "b4_a02_e09",
                    },
                    {
                        "text": "Left unguarded in the festival quarter for an hour, Hwi receives an innocuous floral ribbon concealing a coded warning from Bene Gesserit watchers on the square.",
                        "next": "b4_a02_e15",
                    },
                ],
            },
            {
                "text": "Send Duncan Idaho as her ceremonial escort from the landing pad to watch how two captives react.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan greets the ambassador with old Caladan courtesy, and the sudden gentleness in Hwi's eyes softens the rigid suspicion gripping his shoulders since awakening.",
                        "next": "b4_a02_e09",
                    },
                    {
                        "text": "Moneo protests sharply that throwing an unstable new ghola straight into the path of an Ixian psychological weapon invites a catastrophe neither of them will survive.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "Across the optical relay you see Duncan's hand linger half a heartbeat longer than protocol requires when steadying Hwi's step—an unscripted spark outside Ixian models.",
                        "next": "b4_a02_e16",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your spice-trance outward around Hwi's opaque void to trace the ripples she creates in everyone nearby.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Though Hwi herself remains an unreadable silence, the bending trajectories of Moneo, Duncan, and the Ixians around her illuminate the exact contour of her tender menace.",
                        "next": "b4_a02_e15",
                    },
                    {
                        "text": "Pressing your oracle sight against the no-globe residue sends a sharp migraine hammering behind your brow, reminding you how fiercely you once hated the cage of total foreknowledge.",
                        "next": "b4_a02_e16",
                    },
                    {
                        "text": "Where her shadow intersects a distant bridge over rushing water, the oracle thread frays completely—thrilling you with the first genuine surprise in three thousand years.",
                        "next": "b4_a02_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e08",
        "title": "Drums of the Approaching Festival",
        "prose": (
            "Bronze kettle-drums roll across the stone avenues of Onn, summoning pilgrims, guild factors, and Fish Speaker legions to the decennial Feast of Siaynoq. "
            "Columns of lean women warriors march in liquid unison beneath hawk standards, their green-and-gold tunics crisp, their eyes bright with militant devotion. "
            "Beside your royal dais, Duncan watches them pass in furrowed silence, struggling to reconcile this all-female army of administrative zealots with the bearded desert Fedaykin he once fought beside."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Explain to Duncan why male armies eventually turn predatory on their own populace while Fish Speakers preserve civil cohesion.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo reinforces your lesson with three millennia of garrison ledgers; Duncan listens skeptically yet concedes that the streets of Onn show none of the old Jihad's looting.",
                        "next": "b4_a02_e16",
                    },
                    {
                        "text": "Duncan scoffs outright, insisting that soldiering stripped of rough brotherhood becomes priestcraft with lasguns, far more fanatical than any honest mercenary regiment.",
                        "next": "b4_a02_e09",
                    },
                    {
                        "text": "While arguing doctrine with Duncan, Moneo privately notes two Fish Speaker sub-commanders exchanging glances that belong less to imperial devotion than to Siona's underground.",
                        "next": "b4_a02_e10",
                    },
                ],
            },
            {
                "text": "Have the Fish Speaker guard salute Duncan with formal swordmaster honors to ease his wounded pride.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A hundred steel blades flash in immaculate unison at Moneo's signal; Duncan returns the salute stiffly, surprised by the genuine martial discipline pulsing beneath their hymn.",
                        "next": "b4_a02_e09",
                    },
                    {
                        "text": "Duncan mutters under his breath that their reverent eyes look at him like a prized breeding stallion rather than a commander who bled on Arrakis.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "The parade honors calm Duncan publicly, yet one fierce young captain lingers in the rear rank, studying his sword-grip with unmistakable revolutionary appetite.",
                        "next": "b4_a02_e16",
                    },
                ],
            },
            {
                "text": "Order the drummers to quicken the cadence into the ancient Fremen war-rhythm before the Museum parade begins.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The fierce desert beat electrifies the plaza; Moneo feels the crowd sway like a single beast as thirty-five centuries of ancestral memory surge beneath silk banners.",
                        "next": "b4_a02_e10",
                    },
                    {
                        "text": "Duncan's shoulders tense as pilgrims clap out of time to a rhythm that once announced blood-raids, appalled to hear Fremen courage reduced to festival theater.",
                        "next": "b4_a02_e16",
                    },
                    {
                        "text": "The thunderous percussion masks a hurried courier exchange beneath the colonnade where Ixian attendants pass coded spice-vials to a hooded Tleilaxu observer.",
                        "next": "b4_a02_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e09",
        "title": "The Village of the Museum Fremen",
        "prose": (
            '"They wear patched stillsuits to prove they remember thirst, then wash the dust from their ankles in heated basins." — From the Festival Chronicle of Onn. '
            "Inside a walled sand-plot kept dry by hidden subterranean heaters, the Museum Fremen enact their prized festival pageant. "
            "Soft-bellied actors in unsealed noseplugs chant mispronounced Chakobsa hymns around synthetic spice-coffee braziers while canal mist hangs above the adobe rim. "
            "Duncan stares at the spectacle until his knuckles bleach white against his thigh."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_duncan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Let the pageant run untouched and ask Duncan what happens to any fierce tribe once its enemies vanish.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan watches a boy giggle while fumbling a ritual water-ring, and a bleak comprehension dawns across his face: comfort has hollowed his fiercest allies more thoroughly than Sardaukar blades.",
                        "next": "b4_a02_e17",
                    },
                    {
                        "text": "He rounds on your cart in blistering rage, charging that you intentionally preserved this pathetic circus just to mock the dead tribes who raised Paul to the throne.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "While Duncan rails at the actors, an elderly seamstress mending stillsuit hems meets your eye with dry desert clarity, revealing a tiny kernel of real lore still hiding inside the farce.",
                        "next": "b4_a02_e19",
                    },
                ],
            },
            {
                "text": "Step down from imperial formality to correct the troupe's garbled desert posture with gentle historical precision.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The humbled performers adjust their shoulders and chant with sudden solemnity, briefly catching the austere shadow of Sietch Tabr while Duncan watches in reluctant silence.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "The troupe's patron grows flustered and overly theatrical, turning your careful correction into an absurd pantomime that leaves Duncan sickened by imperial sycophancy.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "Your nostalgia briefly pleases the museum elders, yet inside your memory Stilgar's phantom laughs bitterly that no lecture can put real salt back into tame blood.",
                        "next": "b4_a02_e17",
                    },
                ],
            },
            {
                "text": "Dismiss the performers early and strip their subsidy so only those who endure the dry Sareer may wear stillsuits.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shocked silence sweeps the sand-enclosure before Duncan nods once in grim approval, glad to see the counterfeit desert stripped of its velvet stipends.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "Museum elders fall weeping before the royal cart, protesting that they preserved the sacred liturgy faithfully under your own ancestors' charters for thirty generations.",
                        "next": "b4_a02_e17",
                    },
                    {
                        "text": "Stripped of imperial coin, two humiliated village youths slip out through the back drainage culvert that same night, carrying grievances straight toward Siona's rebel camp.",
                        "next": "b4_a02_e18",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Seal the enclosure's breeze with dry desert command and show Duncan how a true water-lock breathes.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even caged in sandtrout flesh, your exact desert craft silences the courtyard; Duncan's throat tightens as authentic wind-discipline slices cleanly through centuries of theater.",
                        "next": "b4_a02_e17",
                    },
                    {
                        "text": "The theatrical villagers shrink away in terror from the sudden severity of true Arrakis, reminding Duncan how completely the galaxy has forgotten the merciless desert mother.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "Duncan absorbs the old Fremen cadence hungrily, yet realizes in the same breath that you alone among living creatures still remember how to survive without irrigated water.",
                        "next": "b4_a02_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e10",
        "title": "The Paper Crysknife of Tuono",
        "prose": (
            "At the center of the museum square, a stout ceremonial naib kneels on damp carpets and lifts a lacquered velvet cushion. "
            "Upon it rests a pale replica crysknife cast from ivory polymer, its blade blunted so no clumsy tourist or pilgrim might draw blood during the festival oath. "
            "Behind the kneeling elder, Duncan's breathing turns ragged. "
            "Once, a real tooth of Shai-Hulud could never be sheathed unblooded, and no outsider survived seeing its milky edge."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Accept the blunted replica solemnly and tell Duncan that even hollow myths serve as pressure valves for a quiet empire.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The naib beams in tearful pride as you touch the synthetic hilt; Moneo quietly notes how cheaply theatrical sanctity keeps thirty rural provinces docile.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "Duncan steps forward and knocks the velvet cushion aside with a bark of disgust, daring your Fish Speakers to arrest him for insulting a plastic toy.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "As your hand brushes the fake pommel, Moneo recognizes the carved hallmark of an Ixian foundry—proof that even Fremen relics are now manufactured off-world for profit.",
                        "next": "b4_a02_e20",
                    },
                ],
            },
            {
                "text": "Snap the synthetic blade between two fingers so the crowd feels the difference between memory and museum rot.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Polymer splinters scatter across the velvet like dry bone; gasping crowds drop to their knees while Duncan's eyes kindle with the first real respect he has shown you.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "Moneo pales at the sudden flash of the Worm's terrifying strength, fearing the broken idol will panic pilgrims moments before the sacred rite of Siaynoq.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "The shattered relic thrills Duncan aloud, yet quietly confirms to Moneo that your impatience with safe domesticity means you will soon unleash a far harsher purge.",
                        "next": "b4_a02_e18",
                    },
                ],
            },
            {
                "text": "Hand the faux knife to Duncan and invite him to instruct the museum elder in the old laws of blood.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan holds the weightless blade gently, speaking in a low voice about Jamis, Stilgar, and the cost of every drop of water until the embarrassed elder lowers his eyes.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "Refusing to play court pedagogue, Duncan drops the polymer hilt at your cart's treads and walks away toward the Fish Speaker barracks with mutinous stride.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "While Duncan lectures the cowed villagers, a watching Tuono courier scribbles down every phrase of the ghola's defiance to repeat word for word to Siona.",
                        "next": "b4_a02_e19",
                    },
                ],
            },
            {
                "text": "[VOICE] Command the square into breathless stillness and strip away every lie clinging to their gilded rite.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Three thousand years of vocal gravity freeze the courtyard mid-breath; villagers weep in sudden terrible clarity as your words lay bare the emptiness of safe nostalgia.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "Duncan resists the overwhelming tonal wave with clenched teeth, muttering that a god who strips people of their desert cannot blame them for clinging to paper knives.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "Moneo bows under the resonance while privately shuddering: when your Voice rings with such unfiltered contempt, the predatory Worm is dangerously close to surfacing.",
                        "next": "b4_a02_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e11",
        "title": "First Audience with Hwi Noree",
        "prose": (
            "Tall amber windows cast slanted shafts of afternoon sun across the Citadel's quiet reception vault. "
            "Hwi Noree enters without guards, wearing simple dark Ixian weave unadorned by jewels or house crests. "
            "Where seasoned generals flinch from your towering gray bulk and hot cinnamon exhalations, she walks right up to the royal cart and looks directly into your boyish Atreides eyes with luminous, unguarded compassion. "
            "An ache sharper than any lasgun slices across three thousand five hundred years of armor."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Lower your cowl and speak to her openly as the mortal Atreides boy trapped beneath four tons of sandtrout.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi listens with folded hands and warm stillness, answering not the terrifying God Emperor but the lonely boy who surrendered his skin so humanity might live.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "Moneo clears his throat sharply from the doorway, terrified to watch your immortal composure crack within minutes of an Ixian ambassador stepping inside the vault.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "Her tears appear utterly unfeigned, yet a cold Bene Gesserit splinter inside your memory whispers that the deadliest traps never know they are weapons.",
                        "next": "b4_a02_e21",
                    },
                ],
            },
            {
                "text": "Confront her immediately with the truth that Ix engineered her cells in a no-globe specifically to undo you.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi neither denies nor recoils; she admits her origin with heartbreaking candor, insisting that even a creature born as a lure can still choose honest devotion.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "A flash of quiet dignity steadies her gaze as she asks whether you have grown so suspicious that genuine kindness seems more monstrous than assassination.",
                        "next": "b4_a02_e21",
                    },
                    {
                        "text": "Your blunt accusation reveals nothing she did not expect, yet her subtle glance toward the blank ceiling confirms Ix never told her how fully you welcome blindness.",
                        "next": "b4_a02_e19",
                    },
                ],
            },
            {
                "text": "Keep diplomatic armor high and confine the audience strictly to Ixian spice tariffs and machine treaties.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi meets your formal protocol with effortless grace, reciting trade schedules accurately while leaving a quiet scent of cedar and calm hanging in the cold hall.",
                        "next": "b4_a02_e21",
                    },
                    {
                        "text": "Your stiff bureaucratic barrier fails to convince even Moneo, who sees your stubby flipper-hands trembling slightly against the control deck whenever she speaks.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "Hwi accepts the chilly briefing politely, yet leaves behind a single folded poem of Ixian mourning whose meter echoes Malky's private voice with uncanny precision.",
                        "next": "b4_a02_e20",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Consult Chani and Jessica within your inner council to test whether Hwi's goodness hides artifice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Both Chani's desert instinct and Jessica's Truthsense concur in hushed wonder: Hwi carries no conscious deceit, making her engineered purity the most devastating gift ever sent.",
                        "next": "b4_a02_e19",
                    },
                    {
                        "text": "Ancestral voices clamor in sudden jealous alarm, warning that longing for a woman you can never embrace in human flesh will unhinge your iron balance.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "The inner council confirms her sincerity completely, while Paul's quiet voice murmurs a sobering twist: Ix forged her to make you finally desire your own death.",
                        "next": "b4_a02_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e12",
        "title": "Anatomy of an Ixian Compassion-Trap",
        "prose": (
            "After Hwi Noree withdraws to the guest loggia, you summon the senior Ixian liaison into the acoustic gallery where every heartbeat echoes against vaulted basalt. "
            "You already smell Malky's sardonic fingerprint across every contour of Hwi's mind: gentle where Malky was cruel, luminous where he was cynical, sculpted inside a no-globe to strike the sole unprotected seam in your armor. "
            "The technocrat stands rigid beneath your immense shadow, unsure whether he is about to be rewarded or crushed."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Praise Ixian craftsmanship openly and ask whether Malky himself chose the genetic inversions that shaped Hwi.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disarmed by your ironic applause, the liaison lets slip that Malky spent nine years refining Hwi's temperament inside the null-sphere to mirror everything you once mourned.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "The technocrat stiffens defensively and denies any improper engineering, insisting that Ixian ambassadors are chosen purely by aptitude rather than genetic inversion.",
                        "next": "b4_a02_e21",
                    },
                    {
                        "text": "Your wry appreciation hides a sharp trap: the envoy departs convinced you are already ensnared, unaware you have just mapped the exact emotional bait Ix relies upon.",
                        "next": "b4_a02_e22",
                    },
                ],
            },
            {
                "text": "Warn the envoy coldly that if Ix tries to weaponize Hwi's innocence further, you will starve their shipyards of melange.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sweat beads across the technocrat's collar as your threat reverberates through the gallery; he pledges full diplomatic transparency and surrenders his coded ledger on the spot.",
                        "next": "b4_a02_e21",
                    },
                    {
                        "text": "With quiet desperation, the envoy counters that cutting Ixian spice quotas will halt the non-prescient navigation engines you yourself quietly commissioned a decade ago.",
                        "next": "b4_a02_e22",
                    },
                    {
                        "text": "He bows out promising restraint, yet sends a covert pulse down to the harbor confirming that your protective fury over Hwi proves Malky's arrow struck home.",
                        "next": "b4_a02_e20",
                    },
                ],
            },
            {
                "text": "Command that Hwi remain permanently at your court while her Ixian handlers are ordered back to orbit.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stripped of their handler network, the Ixians yield grimly; Hwi remains behind in serene solitude, free at last from the watchful engineers who shaped her childhood.",
                        "next": "b4_a02_e22",
                    },
                    {
                        "text": "The liaison protests that detaining an accredited ambassador without her staff violates every Landsraad convention still standing under the God Emperor's peace.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "Expelling the technocrats looks like imperial mastery, yet Hwi quietly realizes you only isolated her because you cannot bear another soul watching your vulnerability.",
                        "next": "b4_a02_e21",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct the no-globe's energy budget from the envoy's speech cadence and radiation traces on his cuff.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Connecting faint ozone tarnish on his silver braid to Ixian power tariffs yields the chamber's true scale; the stunned envoy realizes your intellect still pierces what prescience cannot.",
                        "next": "b4_a02_e20",
                    },
                    {
                        "text": "Cornered by your razor deduction, the technocrat clams shut behind Guild diplomatic immunity, terrified you are about to raze Ix's underground laboratories.",
                        "next": "b4_a02_e21",
                    },
                    {
                        "text": "Your Mentat model confirms the astonishing truth you silently hoped for: Ix can already scale no-fields large enough to hide entire starships during a future Scattering.",
                        "next": "b4_a02_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e13",
        "title": "The Ixian Envoy's Diplomatic Gift",
        "prose": (
            '"Machines that mimic thought are forbidden by the Butlerian Jihad; machines that merely blind an oracle occupy a far murkier clause." — Ixian Ambassadorial Protocol, Restricted. '
            "On an onyx table between your royal cart and the Ixian delegation sits an exquisite ridulian dictatel paired with a matte black crystal relay. "
            "Moneo hovers stiffly at your flank, recognizing the subtle boundary-probe instantly. "
            "The technocrats watch your face to learn whether the God Emperor will crush their quiet navigation heresy or fund it."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Accept the dictatel graciously and double Ixian research stipends toward navigation relays that bypass Guild Steersmen.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Relief flashes across the chief technocrat's gray eyes as your patronage breaks the Spacing Guild's ancient monopoly, planting mechanical seeds for humanity's post-tyrant Diaspora.",
                        "next": "b4_a02_e21",
                    },
                    {
                        "text": "Moneo whispers urgently beside the lectern that subsidizing near-thinking machines risks awakening fanatic Fish Speaker iconoclasts who still recite the Butlerian commandments verbatim.",
                        "next": "b4_a02_e22",
                    },
                    {
                        "text": "Your generous grant delights the delegation, yet their junior archivist secretly records the transaction to leverage higher spice ransom from panicked Guild navigators.",
                        "next": "b4_a02_e23",
                    },
                ],
            },
            {
                "text": "Reject the black relay with stern Butlerian orthodoxy while keeping only the harmless dictatel for your journals.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Ixian envoy bows stiffly and seals the black relay back in its lead casing, bowing to the orthodox boundary you enforced before Fish Speaker witnesses.",
                        "next": "b4_a02_e22",
                    },
                    {
                        "text": "Moneo senses hidden disappointment in the Ixian retinue; denying them lawful space pushes their most daring engineers deeper underground where even imperial auditors cannot reach.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "Even as you banish the crystal relay aloud, you tap the dictatel's hidden memory recess twice—a private signal telling Ix to keep building in secret.",
                        "next": "b4_a02_e21",
                    },
                ],
            },
            {
                "text": "Hand the matte crystal to Moneo and ask him to judge whether it threatens the Peace of Leto.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo turns the dark crystal in weathered fingers and answers gravely that any device freeing starships from spice dependence fulfills the deepest aim of your burden.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "Caught off guard before foreign diplomats, Moneo stammers a cautious refusal to endorse Ixian hardware, drawing faint condescending smiles from the silver-clad engineers.",
                        "next": "b4_a02_e21",
                    },
                    {
                        "text": "Testing your majordomo in public reassures the Ixians that imperial policy rests on one mortal mind—never guessing how faithfully Moneo conceals your true strategy.",
                        "next": "b4_a02_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e14",
        "title": "Duncan Meets the Ambassador in the Cloister",
        "prose": (
            "Beneath pale evening-blooming vines along the Citadel's terraced cloister, water trickles through narrow marble runnels toward the orchards below. "
            "Through an arched lancet slit high above, you watch Duncan Idaho halt abruptly as Hwi Noree turns from a blossoming spice-plum bough. "
            "Neither of them speaks for several heartbeats. "
            "Two living artifacts crafted by rival powers—one pulled from ancient Atreides dust, one sculpted in Ixian shadow—recognize each other's captive tenderness instantly."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Withdraw silently from the lancet window and allow them an unwatched hour of human conversation.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Granting them privacy costs a piercing pang of solitary envy, yet Hwi's serene fidelity deepens when she learns you refused to spy on her simple kindness.",
                        "next": "b4_a02_e22",
                    },
                    {
                        "text": "Unmonitored under the flowering trellis, Duncan pours out his raw hatred of your metamorphosis, sowing tender confusion between Hwi's compassion for him and her pity for you.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "You turn away from the slit knowingly, letting a mortal spark ignite between them that neither Ixian planners nor Tleilaxu masters ever wrote into their briefs.",
                        "next": "b4_a02_e24",
                    },
                ],
            },
            {
                "text": "Roll your royal cart smoothly into the cloister archway so both remember whose peace frames this garden.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi greets your arrival with unhurried warmth and bridges the awkward silence gracefully, soothing the sudden storm flashing in Duncan's dark Atreides eyes.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "Duncan steps protectively half a pace in front of Hwi as your armored treads crush fallen petals, glaring upward with unmistakable jealousy and defiance.",
                        "next": "b4_a02_e24",
                    },
                    {
                        "text": "Your timely entrance breaks their hushed intimacy aloud, while Hwi quietly notes how swiftly the God Emperor moved the moment another man drew her smile.",
                        "next": "b4_a02_e22",
                    },
                ],
            },
            {
                "text": "Instruct Fish Speaker guards to escort Duncan back to the barracks immediately under strict protocol.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disciplined captains step out from the colonnade and steer Duncan away cleanly before words turn treasonous, keeping court hierarchy intact before the festival night.",
                        "next": "b4_a02_e24",
                    },
                    {
                        "text": "Hwi watches the guards haul Duncan off with wounded sorrow, asking softly when she sees you later why an omnipotent ruler fears two lonely voices sharing dusk.",
                        "next": "b4_a02_e22",
                    },
                    {
                        "text": "Duncan obeys the Fish Speaker escort without drawing steel, yet on the barracks stairs he begins asking quiet questions about where rebel sympathizers gather in Onn.",
                        "next": "b4_a02_e23",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Relive Paul and Chani's brief mortal evening inside your memory so jealousy yields to clarity.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Remembering how love once anchored your father without trapping him cools the Worm's sudden heat; you greet Hwi afterward with luminous composure that moves her deeply.",
                        "next": "b4_a02_e22",
                    },
                    {
                        "text": "The ancestral torrent cuts too sharp, flooding your throat with grief for flesh you surrendered thirty-five centuries ago and making the cloister garden feel suffocatingly small.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "Through Chani's remembered eyes you glimpse the bittersweet truth: Duncan offers Hwi the warm hands you lack, yet her soul aches for the tragic spirit trapped in your hide.",
                        "next": "b4_a02_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e15",
        "title": "Moneo's Warning on the Soft Weapon",
        "prose": (
            "In the narrow whispering gallery behind the audience vault, Moneo drops to one arthritic knee before the royal cart. "
            "His weathered face glistens with quiet sweat beneath the amber glow-globes. "
            "He has watched your eyes follow Hwi Noree's receding silhouette twice in one afternoon, and he remembers every ancient chronicle describing how the Worm's sudden emotional storms once flattened entire palace wings. "
            "Trembling slightly, your faithful majordomo begs you to expel the Ixian woman tonight."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Thank Moneo for his courage and swear that Hwi's tenderness will never deflect the Golden Path.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows his silver head in deep relief, reassured that the disciplined intellect of Leto II still holds the reins over both mortal longing and sandworm wrath.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "Even while murmuring obedience, Moneo's lined brow stays furrowed—he has served you forty years and knows promises spoken in calm light fray fast under longing.",
                        "next": "b4_a02_e24",
                    },
                    {
                        "text": "Your gentle reassurance steadies your majordomo, yet leaves him silently resolved to keep Hwi's schedule tightly insulated from Duncan and Siona's orbit alike.",
                        "next": "b4_a02_e17",
                    },
                ],
            },
            {
                "text": "Admit openly that you choose to keep Hwi beside you even knowing Ix forged her to hurt you.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears stand unexpected in Moneo's eyes as he witnesses your terrible loneliness; rising slowly, he vows to guard the woman who brought brief warmth to your millennium.",
                        "next": "b4_a02_e24",
                    },
                    {
                        "text": "Horror stiffens Moneo's spine as he pleads that an immortal Tyrant cannot afford mortal romance while millions of worlds rest upon his unyielding balance.",
                        "next": "b4_a02_e17",
                    },
                    {
                        "text": "Your confession shocks Moneo into a startling realization: perhaps you welcome Hwi precisely because the final act of your reign is nearer than he dared calculate.",
                        "next": "b4_a02_e23",
                    },
                ],
            },
            {
                "text": "Rebuke Moneo coldly for presuming to measure what a God Emperor can or cannot endure.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo presses his weathered forehead briefly to the cold flagstones in absolute Atreides submission, withdrawing into crisp administrative obedience without venturing another questioning breath tonight.",
                        "next": "b4_a02_e17",
                    },
                    {
                        "text": "Your sandtrout segments twitch with warning tremors and Moneo scrambles backward in raw animal terror, reminded how thin the wall remains between sovereign and predator.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "Silenced by fear, Moneo stops bringing inconvenient warnings to your chamber—leaving subtle reports about Siona's movements sitting unread inside his desk drawer.",
                        "next": "b4_a02_e24",
                    },
                ],
            },
            {
                "text": "[VOICE] Steady Moneo's racing heart with gentle paternal cadence and show him how Hwi accelerates our timetable.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Warm tonal harmonics calm Moneo's dread instantly; seeing Hwi as a catalyst that draws both Ix and rebels into the open restores his fierce administrative clarity.",
                        "next": "b4_a02_e23",
                    },
                    {
                        "text": "Moneo feels the soothing Voice wash across his nerves and whispers painfully that he hates needing vocal solace just to stand upright before his own lord.",
                        "next": "b4_a02_e24",
                    },
                    {
                        "text": "Calmed and obedient again, Moneo misses the one quiet sorrow your controlled resonance hid: you truly do wish you had more time to spend beside Hwi Noree.",
                        "next": "b4_a02_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e16",
        "title": "Bene Gesserit Observers at the Festival Wall",
        "prose": (
            "High above the torch-lit processional avenue of Onn, three black-aba Bene Gesserit emissaries stand motionless behind carved sandstone latticework. "
            "Through your enhanced sight you trace their subtle Truthsense micro-expressions as they weigh both Duncan Idaho's fresh stride and Hwi Noree's impossible radiance. "
            "For thirty-five centuries the Sisterhood has watched your breeding program eclipse theirs, starving on rationed melange while hunting every crack in your imperial armor."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_jessica",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Invite the veiled Reverend Mothers down to your dais to trade sardonic riddles over Hwi's unseen lineage.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The senior Sister descends with taut composure, rattled when you casually expose how baffled Wallach IX remains by a woman conceived outside their genetic registries.",
                        "next": "b4_a02_e24",
                    },
                    {
                        "text": "With sharp Sisterhood poise, the Reverend Mother counters that a tyrant who must borrow Ixian ghosts and Tleilaxu clones has clearly reached the twilight of his line.",
                        "next": "b4_a02_e17",
                    },
                    {
                        "text": "While sparring politely with you beneath the torches, the youngest acolyte silently captures Hwi's scent profile on an oil-cloth to carry back to Chapterhouse.",
                        "next": "b4_a02_e18",
                    },
                ],
            },
            {
                "text": "Remind the Sisterhood watchers that their next melange shipment depends on staying clear of Hwi and Duncan.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The stark threat of spice starvation freezes their black sleeves; the emissaries bow with wintry obedience and withdraw from the balustrade before Siaynoq begins.",
                        "next": "b4_a02_e17",
                    },
                    {
                        "text": "Unmoved by familiar blackmail, the eldest Sister reminds you softly that Wallach IX has outlived every empire that ever squeezed its melange ration.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "They obey your warning toward Hwi publicly while redirecting two covert agents into the Museum Fremen tents to verify whether Atreides traits survived outside your ledger.",
                        "next": "b4_a02_e24",
                    },
                ],
            },
            {
                "text": "Ignore their sandstone perch entirely and speak a quiet phrase only Lady Jessica's descendants would recognize.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The intimate private sign ripples up the gallery; the senior Reverend Mother lowers her hood slightly in grudging kinship toward the ancient sisterhood living inside your mind.",
                        "next": "b4_a02_e18",
                    },
                    {
                        "text": "They stiffen at the unnerving intimacy of your ancestral memory, convinced once more that an Abomination-haunted male god remains the Sisterhood's deepest cautionary terror.",
                        "next": "b4_a02_e24",
                    },
                    {
                        "text": "Recognizing Jessica's personal idiom convinces the lead observer that you still harbor soft nostalgia for the Sisterhood—a misreading you deliberately let stand.",
                        "next": "b4_a02_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e17",
        "title": "The Dark Hall of Siaynoq",
        "prose": (
            '"Siaynoq! I believe! In the dark between heartbeats, the God Emperor shares his breath and his burden." — Oral Liturgy of the Fish Speakers. '
            "Beneath the colossal basalt dome of Onn's festival hall, ten thousand oil lamps sink to spice-blue embers. "
            "Ranks of Fish Speaker commanders fill every stone tier, swaying in breathless expectation as cinnamon incense thickens the darkness. "
            "Moneo waits beside the royal ramp while rumors whisper that his rebellious daughter Siona watches from somewhere in the upper dark."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Raise the ancient liturgical shout cleanly and channel their ecstatic devotion toward disciplined guardianship of the peace.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ten thousand voices answer 'Siaynoq!' like desert thunder rolling across bedrock; Moneo exhales as ecstatic fervor locks smoothly into steadfast civil order across the hall.",
                        "next": "b4_a03_e01",
                    },
                    {
                        "text": "In the highest tier, a cold, unswayed silhouette refuses to bow as the crowd drops to its knees—reminding you that Siona's defiance cuts cleanly through theater.",
                        "next": "b4_a07_e01",
                    },
                    {
                        "text": "Your stately liturgy satisfies the priesthood, yet the hushed awe hides how eagerly certain captains long for a crusade to break three millennia of quiet duty.",
                        "next": "b4_a10_e01",
                    },
                ],
            },
            {
                "text": "Let the silence stretch agonizingly long before speaking so the officers confront their own mortal hunger.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Weeping breaks out softly across the tiers until stillness sharpens into raw self-awareness; Moneo marvels at how silence strips away shallow fanaticism faster than doctrine.",
                        "next": "b4_a07_e01",
                    },
                    {
                        "text": "Tension snaps in the lower galleries as anxious lieutenants press too close to the barrier, forcing Moneo to bark sharp baton signals to restore spacing.",
                        "next": "b4_a10_e01",
                    },
                    {
                        "text": "During the prolonged dark hush, two Fish Speaker couriers slip a stolen wax cylinder from the Citadel library through a service vent toward Siona's network.",
                        "next": "b4_a03_e01",
                    },
                ],
            },
            {
                "text": "Speak against mindless worship from the dais and warn them that all gods eventually turn to dust.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Startled stillness sweeps the amphitheater before thoughtful senior officers nod slowly, grasping the dark lesson you are planting for the century after your fall.",
                        "next": "b4_a10_e01",
                    },
                    {
                        "text": "Devout recruits sob in confusion and cry 'Siaynoq!' louder to drown out your heresy, proving how fiercely mortal hearts cling to a living idol.",
                        "next": "b4_a03_e01",
                    },
                    {
                        "text": "Your deliberate blasphemy stuns Moneo, while an Ixian observer crouched near the air-ducts furiously transcribes every sentence as proof of imperial twilight.",
                        "next": "b4_a07_e01",
                    },
                ],
            },
            {
                "text": "[VOICE] Layer three millennia of ancestral cadence into the cry of Siaynoq so every wavering soul aligns at once.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Resonance vibrates inside every collarbone beneath the basalt dome; the entire Fish Speaker corps breathes as one luminous organism bound wholly to your measured will.",
                        "next": "b4_a03_e01",
                    },
                    {
                        "text": "Even the mighty chord cannot bend one defiant heart in the high shadow; Siona bites her lip until it bleeds rather than echo the collective rapture.",
                        "next": "b4_a07_e01",
                    },
                    {
                        "text": "Your overwhelming vocal mastery welds the assembly tight, yet leaves a sobering sting inside your own awareness: an army this obedient can never outlive its shepherd.",
                        "next": "b4_a10_e01",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e18",
        "title": "Communion of the Divided Wafer",
        "prose": (
            "One by one, Fish Speaker officers ascend the low stone steps to kneel beside your royal cart. "
            "Their cheeks flush in the blue brazier-light as you press brittle wafers of pure melange onto their upturned palms. "
            "The air smells intensely of cinnamon, warm skin, and ecstatic surrender—an engineered liturgy uniting fierce martial loyalty with ancient fertility mysteries. "
            "Across the rail, Moneo watches the procession with practiced calm while Duncan stands stiff as drawn iron."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_OtherMemory",
        "npc": "char_moneo",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Bless each kneeling commander by her forgotten birthplace so devotion remains rooted in living households rather than bloodlust.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Commander after commander rises weeping with quiet dignity rather than frenzy, carrying homeward the steady conviction that the Emperor remembers every modest village across the stars.",
                        "next": "b4_a03_e02",
                    },
                    {
                        "text": "Duncan mutters loudly enough for Moneo to wince, calling the tender ritual the slickest cage ever built to keep warriors kissing their master's chains.",
                        "next": "b4_a07_e02",
                    },
                    {
                        "text": "One young captain pauses half a beat when you name her desert village, realizing with sudden chill that you also know which rebel cousin hides beneath her aunt's cellar.",
                        "next": "b4_a10_e02",
                    },
                ],
            },
            {
                "text": "Double the melange measure on the wafers so the ecstatic vision binds the officer corps for another decade.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Spice-bright rapture ripples swiftly across the stone floor; Moneo records another ten years of unbreakable provincial compliance secured in a single liturgical hour.",
                        "next": "b4_a07_e02",
                    },
                    {
                        "text": "Two ecstatic lieutenants faint against the cart's bronze fenders, sending a sharp spasm of revulsion across Duncan's face as medics drag them gently aside.",
                        "next": "b4_a10_e02",
                    },
                    {
                        "text": "The heavy spice dosage deepens collective bliss aloud, while quietly heightening metabolic addiction across the garrison—a weakness Guild factors carefully note from the balcony.",
                        "next": "b4_a03_e02",
                    },
                ],
            },
            {
                "text": "Break protocol by offering the final spice-wafer openly to Duncan Idaho before the entire assembled corps.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shocked whispers ripple across ten thousand women as Duncan steps forward, accepts the bitter wafer on his tongue without kneeling, and honors the ancient desert bond on equal feet.",
                        "next": "b4_a10_e02",
                    },
                    {
                        "text": "Duncan knocks the wafer cleanly back onto the brass tray, informing the stunned amphitheater that Atreides swordmasters share bread with men, not sacramental bait with gods.",
                        "next": "b4_a03_e02",
                    },
                    {
                        "text": "He swallows the wafer smoothly while locking eyes with a scarred Fish Speaker captain—both recognizing a shared hunger to see the citadel gates broken open someday.",
                        "next": "b4_a07_e02",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Draw on ancient priest-kings within your lineage to judge whether this ecstatic engine is nearing exhaustion.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.11,
                "reactions": [
                    {
                        "text": "Pharaohs and forgotten desert prophets whisper in clear chorus: ritual rapture has reached peak pressure, meaning one fierce shock will now launch humanity outward across uncharted stars.",
                        "next": "b4_a03_e02",
                    },
                    {
                        "text": "Old bloodthirsty monarchs clamor inside your veins to tighten the liturgy into permanent theocracy, forcing you to clamp their seductive pride back beneath Harum's discipline.",
                        "next": "b4_a07_e02",
                    },
                    {
                        "text": "Your ancestral audit reveals a subtle crack in the rite itself: the Fish Speakers love your myth so fervently that they have almost stopped noticing the real creature inside the cowl.",
                        "next": "b4_a10_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e19",
        "title": "Duncan's Scorn at the Ecstatic Chorus",
        "prose": (
            "As the hypnotic chant of Siaynoq swells beneath the dome, Duncan stalks out of the ceremonial alcove and plants himself directly in front of your cart's bronze prow. "
            "His chest heaves, his dark curls slick with incense sweat. "
            "In blistering Caladan bluntness he condemns the entire festival: calling the Fish Speakers a bewitched harem, the Museum Fremen tame pets, and your three-thousand-year peace a gilded swamp rotting humanity's backbone."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Laugh softly and tell him that his moral disgust is the exact ancient compass you keep bringing him back to hear.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your disarming candor drains half the venom from Duncan's rage; blinking in grudging bewilderment, he realizes you value his blunt honesty far more than ten thousand hosannas.",
                        "next": "b4_a03_e03",
                    },
                    {
                        "text": "Duncan snarls that being kept around as an imperial pet conscience is even more insulting than exile, and swears he will not stay tame inside your velvet cage.",
                        "next": "b4_a07_e03",
                    },
                    {
                        "text": "Moneo watches uneasily as your laughter encourages the ghola's insolence, whispering privately that the last Duncan who spoke with such freedom ended beneath shattered marble.",
                        "next": "b4_a10_e03",
                    },
                ],
            },
            {
                "text": "Challenge him to spar bare-handed with Moneo's personal guard so he learns Fish Speakers are no palace ornaments.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "A lean Fish Speaker captain meets Duncan's feint with blinding speed and flips him cleanly onto the flagstones, earning his startled bow of genuine warrior respect.",
                        "next": "b4_a07_e03",
                    },
                    {
                        "text": "Duncan's Tleilaxu-tuned reflexes overwhelm the first challenger harshly, bruising her ribs and turning half the watching brigade cold with silent, dangerous resentment.",
                        "next": "b4_a10_e03",
                    },
                    {
                        "text": "During the lightning clinch, Duncan notices the captain's faint hesitation before striking an Atreides face—quietly tucking away a tactical blind spot in Fish Speaker conditioning.",
                        "next": "b4_a03_e03",
                    },
                ],
            },
            {
                "text": "Remind him grimly that the last time male legions marched under an Atreides banner, sixty-one billion people burned.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The terrible number strikes Duncan like a physical blow; remembering his own horror at Paul's looming Jihad, he lowers his gaze and falls into brooding silence.",
                        "next": "b4_a10_e03",
                    },
                    {
                        "text": "Duncan refuses to yield, shouting back that trading bloody war for three millennia of suffocating obedience merely kills humanity slowly instead of swiftly.",
                        "next": "b4_a03_e03",
                    },
                    {
                        "text": "Moneo nods gravely at the historical rebuke, yet notices Duncan silently counting exits around the amphitheater even while pretending to absorb your moral lecture.",
                        "next": "b4_a07_e03",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Snap your immense forward crest inches from his chin with lightning prana-bindu control to prove who still commands speed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.09,
                "reactions": [
                    {
                        "text": "Impossible mass halts one millimeter from Duncan's throat without stirring a hair; awe replaces mockery as he recognizes the razor discipline still honed inside the Worm.",
                        "next": "b4_a03_e03",
                    },
                    {
                        "text": "Duncan refuses to blink even with hot cinnamon breath scorching his cheek, daring you to finish him like the predecessors he already suspects you buried.",
                        "next": "b4_a07_e03",
                    },
                    {
                        "text": "Moneo nearly collapses in terror at the sudden lunge, realizing the physical speed of the Worm has not dimmed by a fraction—and neither has its perilous volatility.",
                        "next": "b4_a10_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e20",
        "title": "Hwi's Tears Beneath the Amphitheater Arch",
        "prose": (
            "As the final wave of 'Siaynoq!' vibrates through the sandstone ribs of the hall, you glimpse Hwi Noree standing alone inside an unlit side arch. "
            "She does not chant, nor does she recoil from your monstrous silhouette. "
            "Silent tears trace her cheeks in the dim blue glow—not fear of the Tyrant, but piercing grief for the boy who entombed his mortal skin in sandtrout so billions might endure. "
            "Inside your memory, Chani's quiet voice aches in recognition."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_chani",
        "options": [
            {
                "text": "Roll quietly into the shadowed arch and ask her why she weeps for a creature the whole universe fears.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi lays her small warm palm gently against the royal cart's bronze rail and answers that she weeps for the sweetest, bravest sacrifice history will never forgive.",
                        "next": "b4_a03_e04",
                    },
                    {
                        "text": "Her unfiltered pity cuts so deep into your human core that you draw back sharply, terrified that yielding to such tenderness will unravel thirty-five hundred years of iron.",
                        "next": "b4_a07_e04",
                    },
                    {
                        "text": "Standing inside the shadowed arch beside her, you catch the distant metallic glint of an Ixian listening lens sweeping the gallery—someone wants every tender word archived.",
                        "next": "b4_a10_e04",
                    },
                ],
            },
            {
                "text": "Tell her softly that pity is the single weapon sharper than any lasgun, and ask her to remain as your bride.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi meets your luminous blue eyes without hesitation and whispers yes, offering a chaste union of spirits that brings unexpected stillness to your ancient, restless blood.",
                        "next": "b4_a07_e04",
                    },
                    {
                        "text": "She trembles under the immense weight of the proposal, asking gently whether marrying a living god will crush the quiet human conscience that drew you to her.",
                        "next": "b4_a10_e04",
                    },
                    {
                        "text": "Her soft assent seals a radiant pact aloud, yet in the rafters above a hidden Fish Speaker sentry gasps and slips away to spread bewildered rumors through Onn.",
                        "next": "b4_a03_e04",
                    },
                ],
            },
            {
                "text": "Urge her to depart Rakis on the next Ixian shuttle before the storm gathering around your throne consumes her.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi shakes her head with quiet, unshakeable resolve, refusing safety in orbit while insisting that even a doomed season of truth beside you outweighs a century on Ix.",
                        "next": "b4_a10_e04",
                    },
                    {
                        "text": "Your attempt to banish her for her own protection wounds her deeply; she asks why you trust strangers with your death yet deny her the courage to choose.",
                        "next": "b4_a03_e04",
                    },
                    {
                        "text": "Though she refuses the shuttle, your urgent warning alerts her to the coming ambush—quietly confirming that even your prescient haze senses blood waiting beyond Onn.",
                        "next": "b4_a07_e04",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Let Chani's serene desert blessing steady your voice as you accept both Hwi's love and its terrible cost.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Chani's fierce tenderness harmonizes your divided self; you speak to Hwi with crystal clarity, honoring mortal love without flinching from the final bridge waiting ahead.",
                        "next": "b4_a03_e04",
                    },
                    {
                        "text": "The echoing chorus of ancestral lovers momentarily fractures your cadence, causing Hwi to step back in hushed awe at the vast multitude looking out through your eyes.",
                        "next": "b4_a07_e04",
                    },
                    {
                        "text": "Through Chani's remembered poise you embrace the exquisite paradox: Hwi makes your last months bearable precisely so you will surrender the Golden Path with open hands.",
                        "next": "b4_a10_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e21",
        "title": "The No-Globe Interrogation",
        "prose": (
            '"To defeat a god who sees tomorrow, build a room tomorrow cannot enter—and raise within it the one face he cannot refuse." — From the Private Notes of Malky of Ix. '
            "Once the festival lamps relight, you seal the Ixian diplomatic party inside an acoustic basalt chamber beneath Onn. "
            "No guards attend save silent stone. "
            "You demand the exact principles of the no-globe that hid Hwi Noree from your oracle web—knowing the weapon aimed at your heart is also mankind's future refuge."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Offer full imperial amnesty for the no-globe project if Ix commits to building portable chambers for deep-space ships.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Stunned to find their greatest heresy welcomed as imperial policy, the Ixians unlock their shielded memory wafers and pledge full engineering scale for void-ships.",
                        "next": "b4_a03_e05",
                    },
                    {
                        "text": "Suspicious of an obvious snare, the senior technocrat balks and demands Guild-guaranteed spice escrow before revealing a single field-equation to the Citadel.",
                        "next": "b4_a07_e05",
                    },
                    {
                        "text": "They sign your secret research charter eagerly, never guessing that once portable no-ships fly freely, Ix's own monopoly on hidden rooms will shatter in the Scattering.",
                        "next": "b4_a10_e05",
                    },
                ],
            },
            {
                "text": "Threaten to turn the Fish Speakers loose on Ix's subterranean galleries unless they surrender Malky himself.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ashen beneath your booming shadow, the delegation breaks ranks and reveals the subterranean rail-vault where Malky still waits to trade bitter barbs with you.",
                        "next": "b4_a07_e05",
                    },
                    {
                        "text": "The lead envoy lifts his chin with icy pride, warning that bombing Ixian tunnels will blind Guild navigation permanently and plunge every loyal province into dark famine.",
                        "next": "b4_a10_e05",
                    },
                    {
                        "text": "They surrender Malky's coordinates swiftly to spare their factories, while privately warning Hwi through a wrist-pulse that the Tyrant's wrath has turned merciless.",
                        "next": "b4_a03_e05",
                    },
                ],
            },
            {
                "text": "Summon Hwi into the acoustic vault so her own calm honesty strips away the technocrats' diplomatic evasions.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Shamed by Hwi's luminous refusal to lie even for her makers, the Ixian engineers confirm every parameter of the shielded cradle where she grew.",
                        "next": "b4_a10_e05",
                    },
                    {
                        "text": "Bringing Hwi into the interrogation wounds her quiet trust; she pleads gently with both sides to stop dissecting her birth as though she were a mere schematic.",
                        "next": "b4_a03_e05",
                    },
                    {
                        "text": "Watching Hwi defend your intentions to her stunned creators convinces the delegation that their compassion-trap has backfired—binding her far tighter to you than to Ix.",
                        "next": "b4_a07_e05",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce the phase-inversion equation from the acoustic vault's subtle hum and complete Ix's no-globe math aloud.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your flawless mathematical reconstruction leaves the chief Ixian physicist speechless; bowing low, he concedes that only a mind spanning millennia could bridge that final harmonic gap.",
                        "next": "b4_a03_e05",
                    },
                    {
                        "text": "Terrified that their sole technological lever against the God Emperor just evaporated in five sentences, the envoys seal their lips and refuse another word without counsel.",
                        "next": "b4_a07_e05",
                    },
                    {
                        "text": "By casually handing them the missing field stabilizer, you accelerate no-ship creation by half a century—ensuring your unseen successors vanish cleanly beyond any future prescient tyrant.",
                        "next": "b4_a10_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e22",
        "title": "Oath of the Captain of the Guard",
        "prose": (
            "Above the cooling festival square, torchlight flickers across racks of ceremonial silver hawks in the Fish Speaker armory. "
            "You hold out the commander's braided insignia to Duncan Idaho. "
            "He studies the emblem with dark, calculating steadiness—too proud to flee, too loyal to the old Atreides standard to abandon humanity, yet burning to stand close enough to measure your heart and discover where a mortal blade might reach. "
            "Somewhere outside the city walls, Siona waits for news of this appointment."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Pin the silver hawk onto his tunic and grant him full tactical discretion over every Citadel perimeter post.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trusted with real authority rather than hollow ceremony, Duncan squares his shoulders and pledges fierce vigilance over the Citadel while keeping his conscience fiercely independent.",
                        "next": "b4_a03_e06",
                    },
                    {
                        "text": "Moneo's aides whisper alarm behind the steel racks as Duncan immediately demands inspection maps of every canal bridge, water lock, and royal transit corridor.",
                        "next": "b4_a07_e06",
                    },
                    {
                        "text": "Accepting full command satisfies Duncan's pride while giving you an unclouded window into every rebel contact Siona tries to slip past the palace perimeter.",
                        "next": "b4_a10_e06",
                    },
                ],
            },
            {
                "text": "Tell him candidly that you know he intends to judge you—and command him to stay alive until he understands why.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan freezes with the silver hawk half-lifted, caught off guard by your serene refusal to demand blind loyalty; he fastens the clasp and vows to watch closely.",
                        "next": "b4_a07_e06",
                    },
                    {
                        "text": "Irritated by what sounds like another smug imperial riddle, Duncan snaps that no riddle justifies keeping mankind chained under one immortal shadow for thirty-five centuries.",
                        "next": "b4_a10_e06",
                    },
                    {
                        "text": "Your candid dare lodges deep behind Duncan's eyes, making him pause later before trusting rebels who want only vengeance rather than a livable future.",
                        "next": "b4_a03_e06",
                    },
                ],
            },
            {
                "text": "Pair his command formally with Fish Speaker captain Nayla so devotion and skepticism balance one another.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla's immovable poise and Duncan's old-world instincts mesh cleanly on the parade ground, forming an iron shield around the Citadel while setting quiet wheels in motion.",
                        "next": "b4_a10_e06",
                    },
                    {
                        "text": "Duncan scowls openly at the fanatical devotion shining in Nayla's eyes, accusing you of strapping a zealous watchdog right onto his sword-arm from day one.",
                        "next": "b4_a03_e06",
                    },
                    {
                        "text": "Duncan assumes Nayla exists purely to spy on him—never imagining the day you will order her absolute obedience to follow Siona's command even against your life.",
                        "next": "b4_a07_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e23",
        "title": "The Museum Fremen's Forbidden Water-Song",
        "prose": (
            "Near the dying cedar embers beyond Onn's festival wall, most of the Museum Fremen troupe sleep off spiced wine beside their synthetic tents. "
            "One lean white-bearded elder sits awake facing the dry walled horizon of the Sareer, humming a stark, unedited sietch water-lament that somehow survived three thousand years of imperial bowdlerizing intact. "
            "Every dry cadence strikes like wind-scoured quartz across your sandtrout hide, waking Stilgar's solemn voice and Duncan's sudden stillness beside you."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_stilgar",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Sit silently beside the dying fire until the old man finishes, gifting him a genuine water-ring from your vault.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The elder presses the ancient metal ring to his brow without groveling, recognizing a fellow desert keeper; Duncan watches the quiet exchange with softened, haunted eyes.",
                        "next": "b4_a03_e07",
                    },
                    {
                        "text": "Startled out of his reverie by your colossal presence, the old singer stammers apologies for reciting an unsanctioned pre-imperial verse before the God Emperor.",
                        "next": "b4_a07_e07",
                    },
                    {
                        "text": "Accepting the authentic water-ring awakens stubborn pride in the old man's sons, who quietly resolve to learn real dune-craft inside the Sareer instead of festival dances.",
                        "next": "b4_a10_e07",
                    },
                ],
            },
            {
                "text": "Remind Duncan softly that the wild desert will return to Rakis the very hour your body breaks into sandtrout.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan gazes from the singing elder back to your segmented gray scales in stunned realization, comprehending at last that you carry the reborn desert locked inside your veins.",
                        "next": "b4_a07_e07",
                    },
                    {
                        "text": "The revelation only sharpens Duncan's impatient fury—if Shai-Hulud waits imprisoned inside your skin, then killing you becomes an ecological deliverance as well as regicide.",
                        "next": "b4_a10_e07",
                    },
                    {
                        "text": "Hearing your quiet promise of returning dunes stirs the sleeping desert memory in both men, quietly binding Duncan's eventual strike to the rebirth of Arrakis itself.",
                        "next": "b4_a03_e07",
                    },
                ],
            },
            {
                "text": "Order Moneo to record the unedited lyric onto ridulian crystal for the hidden archive beneath Dar-es-Balat.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Preserved alongside your Stolen Journals in indestructible crystal, the unvarnished desert lament joins the true record waiting for free scholars millennia after your fall.",
                        "next": "b4_a10_e07",
                    },
                    {
                        "text": "Duncan sneers bitterly that locking real desert song inside an imperial vault while feeding citizens sweetened folklore proves your library is just a grander museum.",
                        "next": "b4_a03_e07",
                    },
                    {
                        "text": "While copying the verse onto crystal, Moneo notices a coded cadence buried in the refrain—proof that desert smugglers still pass route markers inside ancient songs.",
                        "next": "b4_a07_e07",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Answer the elder's final stanza in the forgotten bass harmony of Sietch Tabr's water-masters.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your ancient desert counterpoint lifts across the dark wall like night wind over singing dunes; tears spill down the elder's cheeks while Duncan stands rooted in solemn awe.",
                        "next": "b4_a03_e07",
                    },
                    {
                        "text": "Stilgar's sharp ancestral grief floods your chest mid-verse, forcing you to cut the cadence short before the monstrous voice of the Worm shatters the fragile nocturnal peace.",
                        "next": "b4_a07_e07",
                    },
                    {
                        "text": "That single resonant stanza teaches Duncan something terrifying: the monster he swore to overthrow still loves old Arrakis more deeply than any living human left on the planet.",
                        "next": "b4_a10_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a02_e24",
        "title": "Dawn After Siaynoq: Three Paths from Onn",
        "prose": (
            "Rose-gold morning pours across the wet stone roofs of Onn as festival banners slacken in the warm river breeze. "
            "On the high Citadel causeway, Moneo presents three sealed dispatches before the mist even lifts off the canals. "
            "Siona Atreides awaits her stern reckoning at the threshold of the dry Sareer; Ixian diplomats request a private treaty chamber beside Hwi Noree; and deep inside your blood the ancestral choir stirs with urgent counsel."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Turn the royal cart toward the dry Sareer to test Siona Atreides where water ends and truth begins.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo swallows hard for his daughter's sake yet obeys instantly, ordering dry provisions loaded for the march that will determine whether humanity survives Kralizec.",
                        "next": "b4_a03_e08",
                    },
                    {
                        "text": "Hwi gazes wistfully after your turning cart from the terrace, sensing that the austere desert trial pulls the immortal Tyrant far away from mortal warmth once again.",
                        "next": "b4_a07_e08",
                    },
                    {
                        "text": "Your swift departure toward the Sareer leaves Duncan watching from the ramparts, quietly confirming that whatever secret binds Moneo's daughter to you waits out in the sand.",
                        "next": "b4_a10_e08",
                    },
                ],
            },
            {
                "text": "Convene the Ixian embassy beside Hwi Noree to lock down no-room treaties and announce your royal betrothal.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Radiant quiet warms Hwi's eyes as your decision unites mechanical invisibility with mortal tenderness, drawing Ixian science and Guild fear cleanly onto your chosen board.",
                        "next": "b4_a07_e08",
                    },
                    {
                        "text": "Moneo objects tightly that lingering in diplomatic intrigue delays Siona's desert trial while rebellious cells gather boldness across every canal town outside Onn.",
                        "next": "b4_a03_e08",
                    },
                    {
                        "text": "Summoning the Ixians publicly triggers frantic coded traffic from Guild Steersmen in orbit, revealing how deeply they dread losing their monopoly over star-lane navigation.",
                        "next": "b4_a10_e08",
                    },
                ],
            },
            {
                "text": "Retire to the silent basalt crypt beneath the Citadel to commune with your ancestral council and sharpen every discipline.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "In the cool mineral dark, Paul, Chani, and Harum align around your center, tempering your Voice and prescient clarity for the perilous convergence ahead.",
                        "next": "b4_a10_e08",
                    },
                    {
                        "text": "Moneo frets outside the sealed bronze doors, warning that withdrawing into inner communion right after Siaynoq invites both Duncan and Ix to test your perimeter.",
                        "next": "b4_a03_e08",
                    },
                    {
                        "text": "Descending into solitude grants Hwi an unguarded morning on the Citadel battlements where her gentle grief inadvertently wins over three hardened Fish Speaker captains.",
                        "next": "b4_a07_e08",
                    },
                ],
            },
            {
                "text": "[MENTAT] Synchronize all three vectors—Siona's desert ordeal, Ixian no-rooms, and Duncan's watch—into one seamless endgame clock.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every dispatch clicks into exact harmonic sequence; Moneo stares in hushed wonder as seemingly scattered court dramas snap together into the final architecture of the Golden Path.",
                        "next": "b4_a03_e08",
                    },
                    {
                        "text": "Even the sharpest Mentat calculus hits a radiant blind boundary around Hwi and Siona, reminding you that no machine of logic can force free human beings onto fixed rails.",
                        "next": "b4_a07_e08",
                    },
                    {
                        "text": "Mapping every thread simultaneously confirms the price awaiting you at a wet river gorge—and for the first time in three millennia, your tired human heart welcomes the horizon.",
                        "next": "b4_a10_e08",
                    },
                ],
            },
        ],
    },
]
