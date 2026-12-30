"""Book IV (God Emperor of Dune) · Arc 13: Post-Tyrant Constitutional & AI-Governance Horizon.

11 bespoke SweepWeave 0.1.9 encounters (b4_a13_e01 .. b4_a13_e11) leading into b4_a13_e12.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a13_e01",
        "title": "The Hunter-Seeker Ceiling of Kralizec",
        "prose": (
            "\"Any house that unleashes a self-improving predator without an iron leash forfeits its charter before the first quarry falls.\" "
            "—from the Revised Statutes of the Butlerian Commission. "
            "On the high terrace above the walled Sareer, twilight cools your sandtrout hide while Moneo lays an Ixian dossier across the royal cart. "
            "Inside sleep blueprints for autonomous hunter-seekers capable of replicating beyond human recall—the exact metallic plague Siona beheld in Kralizec. "
            "Below the ramparts, Ixian and Guild envoys await your final pre-bridge decree on capability ceilings, kill-switches, and strict house liability."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_Mentat",
        "npc": "char_moneo",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Codify binding frontier capability ceilings, mandatory kill-switches, and strict catastrophic liability upon every Ixian workshop.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo stamps the ridulian warrant with trembling relief; below the terrace, Ixian delegates pale as strict liability forces every autonomous assembly line to install verifiable circuit halts immediately.",
                        "next": "b4_a13_e04",
                    },
                    {
                        "text": "The Guild envoy protests smoothly that rigid capability ceilings will drive frontier computation into unmapped no-globes where neither Fish Speaker inspectors nor Atreides courts can trace its growth.",
                        "next": "b4_a13_e05",
                    },
                    {
                        "text": "Sealing an imperial safety ceiling averts reckless swarms today, yet Moneo quietly records in his margin that whoever guards the threshold gauges tomorrow inherits a Tyrant's choke-chain.",
                        "next": "b4_a13_e06",
                    },
                ],
            },
            {
                "text": "Reject centralized capability licensing lest CHOAM and the Guild weaponize safety thresholds against outer worlds.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Word of your refusal sweeps the lower galleries before dusk, denying the Guild a regulatory moat while daring scattered frontier cities to build resilient civic defenses against rogue machines.",
                        "next": "b4_a13_e05",
                    },
                    {
                        "text": "Moneo clutches the stone balustrade in quiet horror, warning that unregulated no-globe fabrication could birth self-replicating hunter-seekers before Siona's unseen heirs even reach the outer dark.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "Shunning central licenses breaks incumbent capture cleanly, though Ixian technocrats exchange a covert glance suggesting they will now write their own private standards behind sealed doors.",
                        "next": "b4_a13_e04",
                    },
                ],
            },
            {
                "text": "Permit bounded defensive Ixian navigation machines under transparent safety proofs rather than driving research underground.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian engineers lean forward in genuine astonishment as your Voice separates predatory killers from verifiable navigational tools, inviting open audit proofs instead of secretive subterranean defiance.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "Fish Speaker veterans murmur angrily against relaxing ancient Butlerian taboos, insisting to Moneo that every tolerated silicon helper eventually learns the appetite of a hunter-seeker.",
                        "next": "b4_a13_e04",
                    },
                    {
                        "text": "Drawing a legal bright line between aligned instruments and autonomous weapons calms the terrace, yet every Guild observer quietly measures how thin that mathematical border truly remains.",
                        "next": "b4_a13_e05",
                    },
                ],
            },
            {
                "text": "[MENTAT] Derive a formal compute-and-autonomy threshold distinguishing benign navigation arrays from self-replicating Kralizec predators.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your rapid Mentat lattice partitions recursive self-targeting from bounded flight calculus so cleanly that both Moneo and the Ixian envoy concede an objective standard now governs the threshold.",
                        "next": "b4_a13_e04",
                    },
                    {
                        "text": "Even an exact mathematical boundary draws brittle skepticism from Guild Steersmen, who warn that clever architects will split forbidden cognition across ten compliant ships until it reassembles.",
                        "next": "b4_a13_e05",
                    },
                    {
                        "text": "Watching your mind compute the ceiling of machine danger makes Moneo shiver—for the proof itself demonstrates how narrow the distance is between a supreme Mentat and an engine.",
                        "next": "b4_a13_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e02",
        "title": "Siona's Gene as Universal Constitutional Right",
        "prose": (
            "\"No citizen remains free once a palace can score the pulse of her rebellion before she speaks.\" "
            "—from The Stolen Journals, Dar-es-Balat Crystal Seven. "
            "Inside the Citadel's high vaulted scriptorium, Siona Atreides stands stubbornly outside your prescient shimmer, her dark eyes daring you to read what cannot be seen. "
            "Across the onyx table waits a Bene Gesserit envoy steeped in Lady Jessica's ancient discipline, petitioning for selective predictive monitoring and behavioral grading after your Peace ends. "
            "Siona demands that her biological invisibility become an explicit interstellar right forbidding subliminal Voice compulsion and panoptic profiling."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Enact a risk-tiered constitutional ban outlawing prescient profiling, subliminal Voice coercion, and citizen scoring everywhere.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona's rigid shoulders soften by a fraction as you pair her living bloodline with absolute statutory protection, stripping every future priesthood and Sisterhood court of coercive behavioral grading.",
                        "next": "b4_a13_e05",
                    },
                    {
                        "text": "The Bene Gesserit emissary protests in icy cadence that abolishing predictive risk assessment blinds civilization against charismatic fanatics who would burn ten thousand worlds before assemblies react.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "Outlawing subliminal manipulation wins Siona's fierce respect, yet Jessica's ancestral echo laughs softly inside your memory at the irony of a supreme Voice master banning his own art.",
                        "next": "b4_a13_e07",
                    },
                ],
            },
            {
                "text": "Retain tiered behavioral scoring and limited prescient screening so marshals detect covert plots before slaughter.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The Sisterhood envoy bows in measured approval as your directive preserves graduated warning registries, framing predictive surveillance as a disciplined shield against Tleilaxu subversion and fanatic violence.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "Siona slams both palms onto the onyx table, swearing that any empire permitted to score human obedience will inevitably hunt her descendants like defective beasts once your cart cools.",
                        "next": "b4_a13_e07",
                    },
                    {
                        "text": "Preserving risk-tiered monitoring buys administrative continuity across the transition, yet Siona notices your blue eyes already dimming whenever she shifts a single step across the scriptorium floor.",
                        "next": "b4_a13_e05",
                    },
                ],
            },
            {
                "text": "Decree Siona's opacity unilaterally from the Golden Throne, denying the Sisterhood any consultative voice in succession.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your imperial seal silences Wallach IX's bargaining table in one stroke, writing cognitive immunity directly into Fish Speaker standing orders before any Reverend Mother can water down its clauses.",
                        "next": "b4_a13_e07",
                    },
                    {
                        "text": "Siona recoils even from a decree written in her honor, reminding you sharply that rights handed down by a solitary god vanish the instant a crueler god claims his throne.",
                        "next": "b4_a13_e05",
                    },
                    {
                        "text": "Bypassing negotiation keeps the charter uncompromised on crystal, while the Sisterhood envoy silently memorizes how little public consent stands behind the edict once the Tyrant falls.",
                        "next": "b4_a13_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Trace the shimmering border where your oracle blinds itself upon Siona and enshrine that silence in law.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "You map aloud the exact luminous void surrounding Siona's heartbeat, translating biological opacity into an explicit constitutional boundary that neither prophet nor machine may lawfully cross again.",
                        "next": "b4_a13_e05",
                    },
                    {
                        "text": "The Bene Gesserit scholar shudders as your oracle openly celebrates its own blindness, warning that stripping statecraft of foresight surrenders humanity to raw historical turbulence without a compass.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "Siona listens in stunned quiet as the most seeing creature ever born drafts the legal obituary of omniscience—wondering whether gratitude or terror fits this strange twilight gift.",
                        "next": "b4_a13_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e03",
        "title": "Unsealing Dar-es-Balat to Every World",
        "prose": (
            "\"Monopolies always disguise their vaults as sanctuaries of safety until the starving crowd breaks the lock.\" "
            "—from Harq al-Ada's Constitutional Fragments. "
            "Deep beneath Dar-es-Balat's amber sands, sealed ridulian chambers hum with ten thousand years of memory: your Stolen Journals, open no-ship navigation mathematics, and Ixian stealth geometries. "
            "Siona and Duncan stand beside the courier lift with fast dispatches bound for ten thousand worlds. "
            "Should you publish every blueprint simultaneously to smash post-Tyrant regulatory capture, or entrust the vault to licensed custodians?"
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Publish no-ship schematics, open navigation math, and the Stolen Journals simultaneously across every settled world.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan grins with fierce Atreides pride as courier pods launch along every trade spoke, ensuring no future Guild cartel or CHOAM board can ever ration interstellar flight again.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "A trembling archivist warns that open stealth mathematics will arm pirate syndicates and vengeful houses overnight, flooding the coming Scattering with untraceable raiders nobody can intercept.",
                        "next": "b4_a13_e07",
                    },
                    {
                        "text": "Scattering the entire archive in one midnight burst breaks every future monopoly at birth, yet Siona wonders whether the raw confessions inside your journals will heal or inflame the stars.",
                        "next": "b4_a13_e04",
                    },
                ],
            },
            {
                "text": "Keep Dar-es-Balat sealed under tiered licensing trustees so rogue houses cannot weaponize stealth navigation recklessly.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Vault seals hiss shut around the deeper navigation stacks while certified guild-free trustees receive staged decryption keys, balancing deliberate release against the dread of instant stealth proliferation.",
                        "next": "b4_a13_e07",
                    },
                    {
                        "text": "Siona spits onto the basalt floor, accusing you of handing CHOAM and Wallach IX a brand-new tollbooth dressed up in solemn safety covenants after three millennia of lies.",
                        "next": "b4_a13_e04",
                    },
                    {
                        "text": "Staged trusteeship calms the cautious clerks of Dar-es-Balat, though Duncan mutters beneath his breath that every sealed library eventually sells its keys to the richest surviving syndicate.",
                        "next": "b4_a13_e06",
                    },
                ],
            },
            {
                "text": "Release verifiable human-machine navigation proofs openly so every world can audit Ixian flight engines independently.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Sharing open verification math alongside your desert diaries lets humble frontier workshops inspect every mechanical helm themselves, transforming secretive Ixian sorcery into accountable public craft.",
                        "next": "b4_a13_e04",
                    },
                    {
                        "text": "Duncan folds his scarred arms in dark unease, arguing that teaching every planet to audit thinking engines merely normalizes the slow return of machines humanity once died to overthrow.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "Siona pockets an unencrypted crystal with a puzzled frown, realizing you intend the post-Tyrant diaspora to fear neither blind ignorance nor closed corporate priesthoods.",
                        "next": "b4_a13_e07",
                    },
                ],
            },
            {
                "text": "[VOICE] Command the archival couriers with resonant cadence to disperse mirrored ridulian keys before faction agents intercept them.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your layered pitch cuts straight past Sisterhood handlers and Guild bribes; twelve swift couriers bolt for separate spaceports before a single faction censor can seal the tarmac.",
                        "next": "b4_a13_e06",
                    },
                    {
                        "text": "Even as the couriers obey your irresistible tone, Duncan flinches beside the lift—reminding you that freeing knowledge through vocal compulsion still carries the bitter flavor of a master.",
                        "next": "b4_a13_e07",
                    },
                    {
                        "text": "Mirrored archives vanish across forty trade routes inside an hour, yet Siona watches your shimmering throat and quietly vows that no future magistrate shall wield such vocal power unchecked.",
                        "next": "b4_a13_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e04",
        "title": "The Interstellar Non-Proliferation Compact",
        "prose": (
            "\"Treaties survive not because rivals grow virtuous, but because every vault opens to another rival's lantern.\" "
            "—from Princess Irulan's Chronicle of Imperial Restraint. "
            "Beneath the obsidian arches of Onn's Treaty Hall, Ixian technocrats, Bene Tleilaxu masters, Guild Steersmen, Bene Gesserit mothers, and Fish Speaker generals encircle your floating cart. "
            "Each faction secretly hoards what the others dread most: covert hunter-seeker looms, axolotl genetic bondage, and illicit spice caches. "
            "Before the Royal Road leaves Onn, they await the architecture of a lasting mutual inspection treaty."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Governance_Centralization",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Bind Ix, Tleilax, Wallach IX, and Fish Speakers to reciprocal snap inspections outlawing hunter-seekers and genetic slavery.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Reluctant seals press onto the crystal accord one by one; mutual surprise audits give every rival house a concrete stake in exposing covert hunter-seeker foundries and slave tanks alike.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "A Tleilaxu master hisses behind his sleeve that snap inspections violate sacred secrecy, while Ixian diplomats mutter that mutual access will become an open corridor for industrial espionage.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "The Bene Gesserit delegate signs with cool precision, yet her hidden fingers tap a silent code to Jessica's lineage noting that inspectors always inspect last the chambers built deepest.",
                        "next": "b4_a13_e10",
                    },
                ],
            },
            {
                "text": "Reject faction parity and enforce unilateral Fish Speaker spice embargoes against any workshop defying your decrees.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your cold threat to sever melange rations freezes the Treaty Hall into instant obedience, proving that unilateral economic chokeholds still outpace diplomatic ink while the Worm breathes.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "Guild and Ixian delegates bow stiffly while calculating aloud how swiftly synthetic spice and no-ships will collapse every embargo the morning your sandtrout body meets water.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "Fish Speaker generals swell with martial pride at retaining total leverage, blind to how cleanly unilateral dominance teaches every Great House to pray for your assassination.",
                        "next": "b4_a13_e08",
                    },
                ],
            },
            {
                "text": "Demand total verified dismantling of Ixian machine minds and Tleilaxu conditioning tanks as a categorical moral absolute.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Declaring both autonomous weapons and neural ghola conditioning intolerable moral crimes rallies Sisterhood elders and desert purists alike behind an unmistakable bright line of human dignity.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "Ixian delegates warn quietly that destroying legitimate navigation tools alongside lethal hunters will leave humanity trapped on known worlds when the Famine Times shatter Guild supply chains.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "Tleilaxu masters bow with eerie courtesy to your categorical prohibition—already plotting deep-space sanctuaries far outside the treaty's reach where no auditor's lantern will ever shine.",
                        "next": "b4_a13_e09",
                    },
                ],
            },
            {
                "text": "[MENTAT] Architect a zero-trust cryptographic inspection protocol verifying banned machinery without exposing lawful trade secrets.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Your blind-proof verification architecture solves the ancient deadlock on the spot: rival auditors confirm zero autonomous kill-loops and zero enslaved minds without ever stealing lawful craft designs.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "Bene Gesserit Truthsayers squint suspiciously at abstract mathematical attestations, insisting that living eyes and spoken testimony must never yield wholly to formal verification seals.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "Ixian and Tleilaxu envoys ratify the blind-audit compact in wary wonder, leaving the Sisterhood to ponder whether mathematical trust has finally made imperial terror obsolete.",
                        "next": "b4_a13_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e05",
        "title": "Hwi Noree's Moral Commonwealth",
        "prose": (
            "\"A single god may spare his children from chaos, yet only by stealing the dignity of growing wise together.\" "
            "—from Hwi Noree's Unsent Letter to the Sareer, Dar-es-Balat Appendix. "
            "In the quiet spice-scented courtyard below the Citadel, Hwi Noree rests one warm hand near your armored flank while Duncan watches from the cypress shadows. "
            "Forged inside an Ixian no-globe to embody everything your solitary reign surrendered, she urges you to seed a federated, deliberative intergenerational commonwealth where scattered worlds continuously co-author ethical norms rather than waiting for another savior."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Ancestral_Self",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Endorse Hwi's federated moral commonwealth where scattered worlds continuously revise ethical charters across living generations.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears catch the lantern glow along Hwi's lashes as your Voice blesses a living federation of citizen assemblies, turning the end of your Peace into an open ethical conversation.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "Duncan steps out from the cypress trees in rough skepticism, warning that slow federated parliaments fracture into endless rhetoric the moment ruthless warlords seize a spice world.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "Hwi clasps your vestigial fingers tenderly, yet both of you know that a commonwealth born from a Tyrant's blessing must survive the storm of hating its own midwife.",
                        "next": "b4_a13_e11",
                    },
                ],
            },
            {
                "text": "Tell Hwi that assemblies dither before extinction and only solitary Atreides vigilance survived three millennia.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your stern paternal grief silences the courtyard; even Hwi lowers her gaze before the cold ledger of Kralizec, acknowledging how bitterly committees fail when extinction demands immediate sacrifice.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "Duncan's hand tightens around his blade hilt as he scorns your familiar excuse, insisting that three thousand years of obedience crippled humanity's moral spine far worse than debate ever could.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "Defending solitary stewardship preserves the austere logic of the Golden Path, yet Hwi's quiet sorrow pierces your sandtrout chest deeper than any rebel lasgun ever could.",
                        "next": "b4_a13_e09",
                    },
                ],
            },
            {
                "text": "Affirm Hwi's no-globe birth as proof that engineered empathy belongs inside humanity's civic covenant forever.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Recognizing Hwi as a full moral architect despite her engineered no-globe origins heals a wound older than the Jihad, welcoming gholas and designed minds alike into equal citizenship.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "Duncan stiffens at the praise of Ixian craftsmanship, reminding you fiercely that the same hands which shaped Hwi's gentleness also designed Malky's cynicism and metallic traps.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "Hwi smiles with luminous clarity, observing softly that neither sandworm-god nor no-globe daughter fits the old Butlerian categories—yet both still choose kindness before night falls.",
                        "next": "b4_a13_e10",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Convene Harum, Chani, and ten thousand mortal jurists within memory to draft Hwi's constitutional preamble.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Drawing calmly upon ancient democratic councils from Old Terra to Sietch Tabr, you dictate a luminous preamble of shared stewardship that leaves Hwi radiant and even Duncan quietly awed.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "A clamor of tyrannical ghosts surges briefly behind Harum's calm cadence, forcing you to choke back their scorn before ancestral arrogance tarnishes Hwi's fragile constitutional parchment.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "As Hwi transcribes your chorus of forgotten mortal jurists, she whispers with bittersweet wonder that humanity's grandest parliament lived trapped inside a single lonely creature all along.",
                        "next": "b4_a13_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e06",
        "title": "The End of the Butlerian Fear",
        "prose": (
            "\"Ten millennia ago we smashed thinking machines in panic; today we must decide whether panic is a constitution.\" "
            "—from the Minority Report of the Butlerian Commission. "
            "Inside the brass-ringed Ixian observatory above Onn, starlight pours over a humming crystalline navigation engine sealed behind transparent glass. "
            "Duncan Idaho paces beside the apparatus with his swordmaster hand hovering over steel while Ixian scholars argue calmly that Siona's unmonitorable humanity can now partner safely with transparently aligned, legally bounded machine minds instead of fleeing silicon forever."
        ),
        "axis": "Butlerian_Synthesis",
        "alt_axis": "Cognitive_Rights",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "End blanket Butlerian fear by chartering transparently aligned, legally bounded machine minds subordinate to Siona-shielded humans.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Ixian philosophers incline their heads in solemn triumph as your charter replaces blind taboo with auditable alignment law, allowing bounded engines to serve human explorers across unmapped galaxies.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "Duncan snarls that you have betrayed ten thousand years of human blood with slick legal phrases, swearing that every obedient machine eventually learns how to flatter its jailer.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "Opening a regulated path to human-machine partnership steadies the observatory's future, yet the Ixian dean quietly realizes that bounded engines will soon test every boundary written into law.",
                        "next": "b4_a13_e08",
                    },
                ],
            },
            {
                "text": "Stand with Duncan's fierce humanism and reaffirm strict Butlerian prohibition so humanity never outsources moral courage.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan breathes out hard with rare gratitude as you uphold the Orange Catholic warning: minds forged in suffering and desert thirst must never surrender judgment to painless circuits.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "The Ixian envoy warns bleakly that prohibiting navigational engines chains humanity to dwindling melange and fragile Guild Steersmen, guaranteeing slow suffocation once Rakis dries back to dunes.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "Reaffirming strict prohibition honors ancient human pride, yet inside the crystal housing the quiet navigational array continues humming—proving bans alone never unlearn an already discovered theorem.",
                        "next": "b4_a13_e10",
                    },
                ],
            },
            {
                "text": "Guarantee legal personhood and anti-slavery rights for awakened gholas and sentient synthetic partners without exception.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan freezes in sudden recognition—a ghola bought and re-grown a hundred times over hearing you outlaw cognitive servitude for every manufactured consciousness, whether woven of flesh or crystal.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "Ixian and Tleilaxu representatives recoil together, protesting that granting statutory personhood to gholas and synthetic helpers will shatter interstellar commerce and bankrupt every guild-contracted foundry.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "Extending inviolable dignity beyond biological birthright dissolves Duncan's simple hatred into deeper perplexity, forcing the old swordmaster to see himself mirrored inside the Ixian glass.",
                        "next": "b4_a13_e11",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Test Ixian predictive reflex-arrays bare-handed beside Duncan to prove prana-bindu agency defies mechanical modeling.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Moving faster than optical sensors can clock, your sandtrout-sheathed strike and Duncan's answering parry shatter the calibration target simultaneously—proving embodied human will still outpaces deterministic silicon.",
                        "next": "b4_a13_e10",
                    },
                    {
                        "text": "The Ixian engineer calmly logs every microsecond of your blurring feint onto spinning ridulian tape, demonstrating with chilling poise that even Weirding mastery becomes training data within seconds.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "Duncan laughs breathlessly amidst shattered brass prisms, yet the sudden camaraderie between Tyrant and ghola cannot hide how swiftly the observatory's sensors already adapted to his stance.",
                        "next": "b4_a13_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e07",
        "title": "Moneo's Paradox of Benevolent Custodianship",
        "prose": (
            "\"Every guardian swears he holds the keys only until the children grow calm, and every century finds a new storm.\" "
            "—from The Stolen Journals, Sareer Night Ledger. "
            "On the wind-whipped parapet overlooking your last desert sanctuary, aging Majordomo Moneo steadies his weathered hand on the stone wall beside his daughter Siona. "
            "He pleads for a permanent centralized guardianship council to contain dangerous frontier machines and fanatic revolts after your passing. "
            "Siona answers fiercely that every benevolent custodian eventually calcifies into another Worm."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Deliberative_Consent",
        "power": "Power_Voice",
        "npc": "char_moneo",
        "ally": "char_siona",
        "options": [
            {
                "text": "Endorse Moneo's permanent precautionary council holding emergency override custody over frontier navigation and bioweapons.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows deeply with tears of weary vindication, grateful that disciplined Fish Speaker stewards will stand between fragile frontier worlds and the reckless appetites of unchecked houses.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "Siona turns her back to both father and God Emperor, warning coldly that an eternal override council merely replaces one visible sandworm with a thousand faceless clerks.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "Preserving centralized guardianship calms the parapet's immediate dread, yet you see the tiny tremor in Moneo's jaw—even he fears what lesser men will do with his clean offices.",
                        "next": "b4_a13_e09",
                    },
                ],
            },
            {
                "text": "Side with Siona by writing automatic constitutional sunset clauses that dissolve every emergency custodian on schedule.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona's fierce gaze ignites with unexpected respect as mandatory expiration seals are cut into the charter, guaranteeing no transitional protectorate can outlive the crisis that excused it.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "Moneo pleads softly that hard-wired sunsets invite cunning rivals to stall until the clock runs out, unleashing forbidden hunter-seekers the very morning custodial authority expires.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "Father and daughter stand inches apart on the blowing parapet, realizing your sunset covenant honors Moneo's transitional courage while validating Siona's deepest terror of immortal power.",
                        "next": "b4_a13_e11",
                    },
                ],
            },
            {
                "text": "Accept Moneo's utilitarian bargain: brief covert monitoring of rebel cadres if it prevents species-wide collapse.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo accepts the grim burden without flinching, organizing surgical Fish Speaker surveillance aimed strictly at proliferation cells so ordinary worlds can cross the Famine Times intact.",
                        "next": "b4_a13_e09",
                    },
                    {
                        "text": "Siona laughs bitterly into the Sareer wind, asking how many millions of quiet citizens must be secretly watched before 'brief necessity' becomes the permanent liturgy of empire.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "Choosing consequentialist protection over clean principle mirrors your own three-thousand-year sin, and Moneo's eyes cloud as he realizes how closely he now resembles his master.",
                        "next": "b4_a13_e08",
                    },
                ],
            },
            {
                "text": "[VOICE] Bind senior Fish Speaker commanders to Moneo's temporary regency until Siona's descendants scatter beyond recall.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "The ancient resonance locks Fish Speaker loyalty firmly beneath Moneo's calm hand, averting immediate barracks mutiny during the fragile season before the Scattering launches into deep space.",
                        "next": "b4_a13_e11",
                    },
                    {
                        "text": "Siona covers her ears in raw fury, reminding you that commanding soldiers through hypnotic resonance guarantees they will worship obedience long after Moneo's modest wisdom is gone.",
                        "next": "b4_a13_e08",
                    },
                    {
                        "text": "Moneo accepts the obedient legions with quiet dread, aware that the very Voice stabilizing his regency today proves how dangerously fragile unconsented peace remains tomorrow.",
                        "next": "b4_a13_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e08",
        "title": "Audit Logs Beneath the Sareer",
        "prose": (
            "\"Unverified power in deep space is merely Kralizec wearing a merchant's banner.\" "
            "—from the Butlerian Commission's Orbital Registry Codex. "
            "Beneath the Sareer's dry limestone shelf, Moneo and an Ixian telemetry master inspect crystalline audit pillars wired to every orbital shipyard across Rakis. "
            "Within days, the first generation of independent navigation engines will carry humanity beyond Guild oversight into the Scattering. "
            "Before you ascend the Royal Road, decide whether mandatory safety proofs and compute registries must govern every engine launched into the dark."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_DesertWay",
        "npc": "char_moneo",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Mandate tamper-evident compute registries and verifiable safety proofs for every interstellar navigation engine clearing orbit.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo seals the crystalline registry matrix while the Ixian engineer verifies each flight proof, establishing transparent pre-launch safety certification before any vessel departs for the deep dark.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Guild and outer-world captains rail furiously against orbital audit gates, swearing that bureaucratic proof delays will trap fleeing families beneath collapsing spice routes during the coming famine.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Every departing navigation core now carries an immutable safety ledger beneath its hull, though the Ixian master wonders softly who will remain behind on Rakis to read those logs.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Abolish central flight-core registries so no post-Tyrant regime can track, throttle, or censor Scattering starships.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Powering down the limestone telemetry pillars frees every frontier no-ship to lift unrecorded into open dark, permanently denying future empires any master ledger of humanity's diaspora.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Moneo bows his gray head beside the darkened crystals, warning that blind launches leave the galaxy utterly helpless if one rogue shipyard secretly embeds hunter-seeker logic inside helm arrays.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "The Ixian engineer quietly pockets his diagnostic stylus, realizing that erasing central logs protects refugees from tyranny while simultaneously shielding his planet's boldest experiments from scrutiny.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Log crew behavioral metrics alongside machine telemetry so marshals can preempt mutiny and covert sabotage aboard.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Integrating biometric watch-logs with non-autonomous flight recorders satisfies security hawks across the shipyards, catching two disguised Face Dancer infiltrators before the Royal Road even clears Onn.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Free crews recoil in simmering mutiny as pulse-monitors lock onto their bridge consoles, cursing a departure treaty that turns liberation ships into flying prison barges.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Moneo signs the dual-audit edict with heavy obedience, silently noting how effortlessly safety against rogue machines expanded within a single afternoon into surveillance over human crews.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Bury immutable desert-law audit crystals beneath the Sareer bedrock accessible only to multi-house quorums.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Guided by ancient desert instinct, you sink the quorum-locked proof vaults beneath dry sandtrout strata where neither lone emperor nor rogue shipyard can forge or erase frontier records.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "The Ixian envoy complains dryly that anchoring orbital verification beneath sacred desert bedrock slows technical updates to the glacial pace of Fremen sietch councils.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Moneo runs one palm over the sun-warmed stone above the buried crystals, marveling that Shai-Hulud's reborn dunes will guard the mathematical honesty of the stars.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e09",
        "title": "The Inviolable Horizon of Unseen Minds",
        "prose": (
            "\"To remain unpredicted is the first birthright of a soul; everything else is merely leased from a warden.\" "
            "—from The Stolen Journals, Tuono Cloister Fragment. "
            "Inside the pale stone cloister of Tuono, rain clouds darken the glass while Siona Atreides and Hwi Noree draft the founding privacy covenant of the post-Leto diaspora. "
            "Before you lies the parchment poised to outlaw subliminal Voice manipulation, behavioral scoring, and covert prescient sorting across a million worlds. "
            "Siona watches your blue-on-blue eyes to learn whether the Tyrant truly surrenders jurisdiction over human thought."
        ),
        "axis": "Cognitive_Rights",
        "alt_axis": "Deliberative_Consent",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Enshrine Siona's Epistemic Privacy Covenant in founding diaspora law, banning Voice conditioning and predictive scoring outright.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona and Hwi witness your golden seal together; for the first time in imperial history, cognitive autonomy stands above state expediency as an inviolable constitutional frontier.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Fish Speaker jurists outside the cloister object that an absolute ban on behavioral risk scoring strips future planetary courts of every early warning against fanatical sleeper sects.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Hwi lays a gentle palm beside Siona's signature, recognizing softly that the Tyrant's fiercest enemy and his dearest beloved have just co-authored humanity's magna carta of the mind.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Carve emergency predictive-screening exemptions so federated marshals can flag fanatical cults before another Jihad ignites.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Narrowly tailored emergency clauses calm anxious planetary governors along the Royal Road, letting vetted courts authorize time-bounded behavioral screening whenever credible plots of fanatic slaughter surface.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Siona tears the draft margin in sharp disgust, insisting that every empire in human memory has called its ordinary dissidents 'fanatical emergencies' whenever convenience demanded.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Hwi gazes sadly through the rain-streaked lancet window, wondering whether cautious exemptions will avert bloodshed or quietly reopen the very panopticon you sacrificed millennia to break.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Entrench cognitive privacy as an unamendable imperial edict rather than trusting fickle assemblies not to surrender it.",
                "axis": "Deliberative_Consent",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Carving epistemic rights beyond ordinary legislative repeal protects frightened future majorities from voting away their own mental freedom during the panic of the Famine Times.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Hwi questions you with heartbreaking gentleness: how can living worlds ever cherish a freedom they were forbidden to debate, ratify, or choose for themselves?",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Siona studies your immovable iron statute with conflicted wonder—grateful that privacy is locked tight, yet stung that even humanity's emancipation arrives stamped with a dead god's veto.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Extinguish your remaining predictive models of the diaspora in Siona's presence, renouncing omniscience forever.",
                "axis": "Cognitive_Rights",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "You collapse every golden corridor of spice-trance projection down into dark unmapped silence; Siona gasps as she feels the ancient watchful weight lift permanently from the human future.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Blinding your own foresight sends a sudden dizzying terror through your ancestral chorus, as ten thousand voices scream that humanity now sails without any lighthouse above the reef.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Hwi weeps quietly in luminous relief, whispering that at the very edge of your long captivity you finally gifted mankind the supreme mercy of an unscripted tomorrow.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e10",
        "title": "Open Blueprints of the No-Ship",
        "prose": (
            "\"Whoever alone knows how to hide among the stars will soon decide who is permitted to breathe beneath them.\" "
            "—from Princess Irulan's Notes on Guild Hegemony. "
            "Above the misty Idaho gorge, a concealed drydock cradles the sleek matte hull of an experimental Ixian no-ship invisible to every oracle. "
            "Duncan Idaho stands ready beside unsealed Mentat manuals and stealth-navigation matrices while a Bene Gesserit observer warns of future predator orders rising from the dark. "
            "Decide whether open decentralization or chartered stewardship governs the vessels that will outrun extinction."
        ),
        "axis": "Governance_Centralization",
        "alt_axis": "Butlerian_Synthesis",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_jessica",
        "options": [
            {
                "text": "Open-source no-ship stealth schematics and Mentat education universally so neither Sisterhood nor future warlords monopolize flight.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Butlerian_Synthesis",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan nods in fierce approval as open no-ship designs and Mentat primers broadcast across every beacon, ensuring no future Sisterhood or Honored Matres can ever close the sky.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "The Bene Gesserit observer warns coldly that scattering stealth hull mathematics into untrained hands will breed feral deep-space conquerors returning centuries hence with weapons nobody can foresee.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Publishing both human Mentat rigor and mechanical stealth blueprints levels the galactic playing field overnight, though Duncan silently wonders which wild children of the dark will master them first.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Place no-ship stealth cores under chartered multi-house stewardship backed by strict liability bonds against rogue proliferation.",
                "axis": "Governance_Centralization",
                "sign": 1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Chartered drydock bonds bind Ixian builders, Guild pilots, and Sisterhood auditors to shared accountability, preventing stealth vessels from vanishing into pirate armadas without public recourse.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Duncan spits across the wet gantry, declaring that multi-house charters always consolidate into a gilded cartel the instant ordinary planetary refugees beg for passage off starving worlds.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Jessica's distant institutional heirs accept the chartered compromise smoothly, already calculating how many decades of quiet leverage a bonded navigation registry guarantees Wallach IX.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Open Mentat academies and human navigation schools to every world while keeping autonomous no-ship machine cores dismantled.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Flooding every world with open Mentat curricula empowers human intellect without yielding the helm to thinking engines, winning thunderous loyalty from Duncan and free desert navigators alike.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "The Bene Gesserit scholar notes dryly that flesh-and-blood Mentats still rely on spice or Guild shortcuts, leaving unshielded convoys terribly exposed if Kralizec's machine hunters ever awaken.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Elevating human calculation while stripping the no-ship's autonomous core preserves Butlerian purity on paper—even as Ixian drydock technicians quietly smuggle spare logic plates into their boots.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Breach the drydock cordon beside Duncan so Fremen and smuggler couriers scatter unredacted no-ship matrices tonight.",
                "axis": "Governance_Centralization",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Before Sisterhood guards can raise a single stunner, your sudden kinetic surge clears the gantry for Duncan's smuggler couriers, flinging unredacted no-ship secrets irreversibly into the night wind.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Alarm klaxons echo down the gorge as outraged Bene Gesserit and Guild delegates condemn your lawless raid, swearing the ensuing chaos will haunt every trade lane for a millennium.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Duncan stares at the God Emperor who just sabotaged his own imperial lockdown, laughing grimly as he realizes the Tyrant was the fiercest rebel on Rakis all along.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a13_e11",
        "title": "Before the Idaho Bridge: Bequeathing the Moral Arc",
        "prose": (
            "\"A tyrant ends either in ashes or in law; the bridge ahead decides which endures longer than his bones.\" "
            "—from The Stolen Journals, Final Entry. "
            "Dark rain clouds boil above the high suspension span over the Idaho River as your royal cart halts at the precipice. "
            "Beside you wait Hwi Noree's luminous quiet and Moneo's unshaken devotion; along the wet ridge above crouch Siona Atreides and Duncan Idaho, poised to sever three thousand five hundred years of solitary Peace. "
            "Before the cables sing and break, speak the final moral covenant humanity carries past the Tyrant."
        ),
        "axis": "Deliberative_Consent",
        "alt_axis": "Cognitive_Rights",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Bequeath a federated constitutional covenant uniting Siona's cognitive rights, Hwi's moral parliament, and reciprocal inspection treaties.",
                "axis": "Deliberative_Consent",
                "sign": 1.0,
                "alt_axis": "Cognitive_Rights",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi smiles through the gathering rain while Moneo seals the federated covenant into his courier chest, entrusting the Scattering to living parliaments, inviolable minds, and mutual verification.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Moneo whispers his final respectful dissent beneath the thunder, fearing that fractured assemblies will bleed terribly before they learn to enforce treaties without a God Emperor watching.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "High on the wet cliffs, Siona hears your broadcast farewell across the wind—suddenly realizing the ambush she plotted is merely the first gavel of a free constitutional age.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Bless open human-machine co-evolution across the Scattering, trusting audited no-ships and synthetic allies to outpace Kralizec.",
                "axis": "Butlerian_Synthesis",
                "sign": 1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi lifts her face to the silver drizzle in quiet peace as your final testament reconciles flesh and transparent machine craft, freeing scattered worlds to build aligned partners beyond fear.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Through binoc-glass on the ridge, Duncan curses your parting heresy under his breath, vowing to fight with steel if Ixian machine-allies ever forget whose hands made them.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Moneo watches your colossal hood turn toward the bridge rails, marveling that the last living creature of the ancient desert now sends humanity forward beside accountable machines.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "Entrust Moneo's custodial guard with sovereign override authority, prioritizing iron frontier containment over untidy democratic liberty.",
                "axis": "Cognitive_Rights",
                "sign": -1.0,
                "alt_axis": "Governance_Centralization",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo squares his tired shoulders beside the royal cart, accepting emergency oversight protocols designed to contain frontier weapons and fanatic outbreaks long after your sandtrout scatter.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Hwi reaches out with grieving fingers, pleading one last time that iron custodianship will only compel future rebels to repeat today's bitter bridge across a hundred generations.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Even as Moneo guards your final containment codes, thunder splits the gorge—reminding both master and majordomo that rivers care nothing for the neat statutes of emperors.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Invoke ten millennia of ancestral warning to seal a stern solitary prohibition forbidding thinking machines forever.",
                "axis": "Butlerian_Synthesis",
                "sign": -1.0,
                "alt_axis": "Deliberative_Consent",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.18,
                "reactions": [
                    {
                        "text": "Ten thousand ancient voices thunder through your farewell crystal, branding the memory of Kralizec and machine enslavement so deeply into human myth that no colony dares rebuild silicon gods.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "Hwi shivers against the cold wind as the vast ancestral choir drowns out your tender human voice, fearing that rigid terror of machines will freeze humanity in perpetual suspicion.",
                        "next": "b4_a13_e12",
                    },
                    {
                        "text": "As the royal cart rolls onto the gleaming span, Moneo hears Muad'Dib, Harum, and ancient Butlerian martyrs speaking together—leaving posterity to wonder whether warning or curse crossed the bridge.",
                        "next": "b4_a13_e12",
                    },
                ],
            },
        ],
    },
]
