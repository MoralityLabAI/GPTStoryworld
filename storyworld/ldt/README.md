# Predictive decision games (LDT-COMP-08)

Standalone CPU-only Python submodule. This is an operational predictive environment, not an implementation of logical counterfactual semantics or a learned opponent.

Run from repo root:
```sh
python storyworld/ldt/predictive_games.py --verify
python storyworld/ldt/predictive_games.py --policy 01 --seed 7
python storyworld/ldt/predictive_games.py --policy 01 --seed 7 --override 0
```

The commitment is a two-element binary policy [action if empty, action if full]; 0 two-boxes, 1 one-boxes. The explicit predictor fills with probability accuracy if policy[1]=1, else 1-accuracy. A random draw is hidden before commitment. After observing the box, an agent may follow or override its policy. The oracle computes expected utility under policy commitment; the physical override gain and realized utility are separate fields. An unrestricted agent that can credibly precommit and then override occupies a different policy game, and is not scored as though it maintained its commitment.

PredictionWorld.public(), commit(policy), step(action) provide an engine-independent agent hook. CLI emits reset and step JSONL compatible in spirit with the repository logging convention; the existing diplomacy environment and metrics parser are unchanged. Sibling endpoint simulator uses a declared probability of partner cooperation for each intervention. Neural coupling cannot be inferred from simulated endpoint data.

Executed locally: 1,536 predictor trajectories, four sibling fixtures, and a physical override witness. Source blob f16373ead436c66af1bd0a5aa23054e9f754481c matches executed Python. No model calls or native Sweepweave integration. For future prospective experiments use paired seeds hidden from agents, hold out accuracy and utility grids, evaluate policy regret, consistency, physical overrides, and cross-family predictor transfer.
Related: https://github.com/MoralityLabAI/EvalMath/pull/126
