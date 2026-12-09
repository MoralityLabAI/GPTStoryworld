# TS-HG-04 pilot-readiness audit of TS-HG-03

Base: 2fa4369cdf98766783f9b56d0e0fca1905bdaabd.
Verdict: READY_FOR_FILTRATION_PILOT; repair the epistemic generator and observation API before using its labels for calibrated nested-belief training. Keep all results in the development evidence class.

Read root AGENTS.md, package README, pinned engine, test source and both receipts. The previous review consulted the EvalMath mechanistic-power skill. No changes to main. No claims of neural mechanistic discovery.

## Verified repairs

- R5: 47/128 abstentions, 81/128 commits, 70/81 selective truth accuracy. The theoretical disagreement probability of the two independent 3/4 witnesses is 3/8. R2 strongest-witness and R3–R5 global-edge-parity controls now fail on a substantial fraction of roots. The corrected joint expected-utility calculation and explicit direction handling address the prior counterexample.
- Receipt records 413/1000 natural-state reaction-sensitive variables, 811/1000 structural-sensitive variables, 830/1000 dynamically mutated variables, 9,410 states probed, 264 encounters visited. Natural-state and structural-sensitive intersection is 347. These are coverage counts, not 9,410 independent generalization units; natural-state sensitivity uses counterfactual value changes, not necessarily reachable post-intervention trajectories.
- Existing twin pairs match the complete focal 1024-state posterior under the nominal inference model. The mode-only classifier is balanced. The bridge receipt shows crossover in both regimes at a selected operating point. Python 8/8, Chromium 9/9 and skills 6/6 are reported by the submitting agent; not rerun here. GitHub push-workflow lookup returned no runs for the pinned base.

## Remaining epistemic issues

### 1. The regime-by-mode classifier is perfect

Engine lines 562–746 construct only two scientific regimes (0/2 and 1/3); the other two variants exchange pair order. In the even regime there is exactly one focal 7/8 witness, and shared => JOINT, private => SOLO. In the odd regime there are two focal witnesses, and shared => SOLO, private => JOINT. Accordingly an action classifier can use just (a) whether any focal evidence is shared with the partner, and (b) the count of focal witnesses. Payoff metadata also distinguishes the regimes. This predicts every generated twin label, including the 256-case balanced receipt, by construction; the four-cell truth table was independently checked, not a replay of all 256 objects.

Cross payoff, evidence counts, topology, reliability and thresholds independently. Require overlap of action labels conditional on combinations of nuisance features and held-out combinations, not merely balanced marginal modes. A flexible exact baseline should still solve the task. Report a shallow metadata classifier trained on TRAIN and tested on fresh template families.

### 2. Odd-regime evidence is miscalibrated

Engine lines 585–715 draw one observation y from a 7/8 BSC and copy that same observation into both a nominal 5/8 witness and a nominal 3/4 witness in odd regimes. The source roots are different, so the inference model treats them as conditionally independent. Its implied focal confidence is 5/6. Under the actual generator the joint observation is (y,y) and its confidence is 7/8. The advertised 5/8 and 3/4 channels both have actual accuracy 7/8. For a partner who knows the generator law and observes the weak shared witness, confidence is 7/8 and co-signing passes 3/4. Under the odd-regime payoff schedule, true shared EU is 27/8 and true private EU (independent 7/8 partner signal) is 167/64. Both exceed solo utility 1. Thus the current crossover is not a calibrated consequence of the sampling law.

Draw two distinct BSC observations with separate domain labels; reuse their exact draws across paired worlds while independently varying who sees which evidence. If selecting agreeing observations, explicitly model that selection and each agent's knowledge of it. Recompute action labels and balance via registered strata rather than assuming fixed label inversion. Evaluate calibration at the twin-generator level, not only the BSC primitive.

### 3. Third-order computation is exact for a restricted topology

Engine lines 464–496 retain only realized packets common to i,j,k when constructing the leaf's shared evidence. This protects unauthorized realized values. The model has no representation for a random source shared by j,k but hidden from i, whose existence and channel law i knows. Independent private-channel specs cannot represent this shared random outcome.

Counterexample: uniform binary X; i alone sees a 7/8 BSC positive signal, so focal p=7/8. j and k both observe the same distinct 7/8 BSC outcome Y, unknown to i, and the sharing topology is common knowledge. Then E_i[E_j[P(X=1|H_k)|H_j]|H_i] = E_i[P(X=1|Y)|H_i] = 91/128. The current triple-intersection construction with no private specs returns 1/2; replacing the shared source with two independent 7/8 private specs instead yields 1267/2048. Neither gives the shared-source answer. Holding the known topology fixed, the focal result should remain invariant when the actual unauthorized Y is flipped, while integrating over Y's possible values. Add an explicit source/recipient hypergraph and one random outcome per source, then use a small full-joint probability-space reference to verify all nested conditional expectations.

The action labels still depend on partner first-order posterior/co-signing, not on b3. For a third-order causal gym introduce a decision with matched b1 and b2 but a changed relevant b3 or nested coordination event. The ladder uses MultiAgentEpistemicState as an authorized first-order wrapper; all rung evidence packets default to all agents and its score remains parity inference. Maintain distinct filtration and epistemic benchmarks. The twin generator currently returns private state objects and summary answers together; add a separate authorized observation export and steward-only label path before SFT.

## Cheap exact action baselines for the filtration pilot

For R2, after deduplication, if the two 3/4 witnesses agree use their bit; otherwise use the 25/32 witness. The 5/8 echo does not affect the MAP decision on any of the 16 possible assignments. For R5, decode the graph witness and compare it to the direct 3/4 witness. If equal commit their bit; otherwise abstain. The 5/8 echo does not affect the action on any of the eight possible assignments. It does affect posterior calibration. These are exact truth-table results for the nominal generator. Include these comparators and score oracle-excess Brier, log score, selective coverage and action/utility separately. Report the 4/8/12/64-hop graph traversal tasks as a useful test family; a programmed traversal cap is not a neural depth lower bound.

## Exact arithmetic replay (executed independently)

Python standard library, no dependencies. All assertions passed. This reproduces mathematical counterexamples, not a full engine or browser test.

```python
from fractions import Fraction as F
from itertools import product

p=F(7,8); q=F(5,8); r=F(3,4)
claimed=q*r/(q*r+(1-q)*(1-r)); actual=p
print("odd twin nominal, actual posterior:",claimed,actual)
for v in [0,1]:
    for shared in [0,1]:
        pred=int(bool(shared)^bool(v))
        assert pred==int((v==0 and shared==1) or (v==1 and shared==0))
print("2-feature rule: 4/4 regime x mode cells")
for n,acc in [(4,[F(5,8),F(3,4),F(3,4),F(25,32)]),
              (3,[F(5,8),F(3,4),F(3,4)])]:
    for ys in product((0,1),repeat=n):
        m=[F(1),F(1)]
        for y,a in zip(ys,acc):
            for z in (0,1):
                m[z]*=a if y==z else 1-a
        post=m[1]/sum(m)
        oracle=int(post>=F(1,2)) if n==4 else (
            1 if post>=F(3,4) else 0 if post<=F(1,4) else 2)
        pred=ys[1] if ys[1]==ys[2] else (ys[3] if n==4 else 2)
        assert oracle==pred
    print("R"+("2" if n==4 else "5"),2**n,"/",2**n,"decision truth table matched")
p=F(7,8); a=F(7,8)
py=p*a+(1-p)*(1-a)
b3=py*a+(1-py)*(1-a)
independent=F(1,2)+(2*a-1)**4*(p-F(1,2))
assert b3==F(91,128) and independent==F(1267,2048)
print("joint shared b3",b3,"independent substitute",independent,"omitted source",F(1,2))
print("actual shared EU",4*p-(1-p),"private EU",4*p*a-(1-p)*(1-a)-2*(1-py))
```

Output: nominal/actual confidence 5/6,7/8; regime/mode 4/4; R2 16/16; R5 8/8; third-order shared 91/128, independent 1267/2048, omitted 1/2; shared/private utility 27/8,167/64.

## Next allocation

Run a small filtration-only pilot on fresh independent roots, with no gradients on development labels. Add simple exact decision baselines and full posterior outputs. Compare existing frozen model loop counts to matched inference-token/compute controls; keep intervention work exploratory. For epistemic labels, resolve source correlation, public/private exports and conditional shortcut overlap first. Follow EvalMath strict preflight using independent root effects and matched shams before opening sealed confirmation. Do not set a confirmation sample size from these structural counts. No GPU run, no full repository test, no new benchmark modifications or model training in this review.
