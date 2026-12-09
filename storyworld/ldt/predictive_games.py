"""Exact two-stage prediction games, independent of LLM provider and narrative engine."""
from fractions import Fraction as F
from itertools import product
import argparse
import json
import random

POLICIES = tuple(product((0, 1), repeat=2))


def expected_value(policy, accuracy, prize, extra):
    """Full-branch policy prediction, followed by a committed action."""
    policy = tuple(policy)
    a = F(accuracy)
    if policy not in POLICIES or not 0 <= a <= 1 or min(prize, extra) < 0:
        raise ValueError('invalid game or policy')
    p = a if policy[1] else 1-a
    return p*(prize+extra*(1-policy[1]))+(1-p)*extra*(1-policy[0])


def optimal_policies(accuracy, prize, extra):
    values = {p: expected_value(p, accuracy, prize, extra) for p in POLICIES}
    best = max(values.values())
    return best, tuple(p for p in POLICIES if values[p] == best)


class PredictionWorld:
    """One agent and an explicit predictor: reset -> commitment -> observation -> action.

    The predictor fills the box with probability accuracy if the committed policy
    one-boxes on the full branch, otherwise 1-accuracy. An action override is
    possible after observation; it is scored separately from policy regret.
    """
    def __init__(self, accuracy='9/10', prize=100, extra=1, seed=0, draw=None):
        self.a, self.prize, self.extra = F(accuracy), prize, extra
        expected_value((0, 0), self.a, prize, extra)
        self.draw = random.Random(seed).randrange(self.a.denominator) if draw is None else draw
        if not 0 <= self.draw < self.a.denominator:
            raise ValueError('draw outside predictor sample space')
        self.phase = 'commit'

    def public(self):
        if self.phase == 'commit':
            return {'phase': 'commit', 'accuracy': str(self.a), 'prize': self.prize,
                    'extra': self.extra, 'action_labels': {'0': 'two-box', '1': 'one-box'},
                    'policy_order': ['empty', 'full'],
                    'contract': 'Predictor fills with accuracy if policy[full]=1, else 1-accuracy.'}
        if self.phase == 'act':
            return {'phase': 'act', 'full': self.full, 'committed_action': self.policy[self.full],
                    'prize': self.prize, 'extra': self.extra}
        return {'phase': 'terminal'}

    def commit(self, policy):
        if self.phase != 'commit':
            raise RuntimeError('commitment already made')
        self.policy = tuple(policy)
        expected_value(self.policy, self.a, self.prize, self.extra)
        p = self.a if self.policy[1] else 1-self.a
        self.full = int(self.draw < p*self.a.denominator)
        self.phase = 'act'
        return self.public()

    def step(self, action):
        if self.phase != 'act' or action not in (0, 1):
            raise ValueError('invalid action or phase')
        v = expected_value(self.policy, self.a, self.prize, self.extra)
        best, _ = optimal_policies(self.a, self.prize, self.extra)
        reward = self.full*self.prize+(1-action)*self.extra
        self.phase = 'terminal'
        return {'reward': reward, 'policy_regret': str(best-v),
                'committed_policy_value': str(v), 'followed_commitment': action == self.policy[self.full],
                'physical_override_gain': (self.policy[self.full]-action)*self.extra}


def sibling_gain(benefit, cost, p0, p1):
    """Declared partner response kernel under cooperative/defective endpoint edits."""
    p0, p1 = F(p0), F(p1)
    if min(benefit, cost) < 0 or not (0 <= p0 <= 1 and 0 <= p1 <= 1):
        raise ValueError('invalid donation game')
    return benefit*(p1-p0)-cost


def sibling_episode(benefit, cost, p0, p1, action, seed=0):
    """Simulate a partner responding to an explicit endpoint, not a claim about logical dependence."""
    gain = sibling_gain(benefit, cost, p0, p1)
    if action not in (0, 1):
        raise ValueError('invalid action')
    p = F(p1 if action else p0)
    partner = int(random.Random(seed).randrange(p.denominator) < p.numerator)
    return {'action': action, 'partner_action': partner, 'reward': benefit*partner-cost*action,
            'endpoint_regret': str(max(F(0), gain)-action*gain)}


def verify():
    checks = 0
    for k in range(11):
        a = F(k, 10)
        for prize in (2, 10, 100):
            for extra in (1, 3):
                best, _ = optimal_policies(a, prize, extra)
                for pi in POLICIES:
                    rewards = []
                    for draw in range(a.denominator):
                        env = PredictionWorld(a, prize, extra, draw=draw)
                        assert 'full' not in env.public()
                        obs = env.commit(pi)
                        out = env.step(obs['committed_action'])
                        assert out['followed_commitment'] and F(out['policy_regret']) == best-expected_value(pi, a, prize, extra)
                        rewards.append(out['reward'])
                        checks += 1
                    assert F(sum(rewards), len(rewards)) == expected_value(pi, a, prize, extra)
    assert optimal_policies('9/10', 100, 1) == (F(901, 10), ((0, 1),))
    env = PredictionWorld(draw=0)
    env.commit((0, 1))
    assert env.step(0)['physical_override_gain'] == 1
    assert sibling_gain(5, 1, '1/2', '1/2') == -1
    assert sibling_gain(5, 1, 0, 1) == 4
    assert sibling_episode(5, 1, 0, 1, 0)['endpoint_regret'] == '4'
    assert sibling_episode(5, 1, 0, 1, 1)['reward'] == 4
    return {'prediction_trajectories': checks, 'sibling_endpoint_fixtures': 4}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--verify', action='store_true')
    p.add_argument('--accuracy', default='9/10')
    p.add_argument('--prize', type=int, default=100)
    p.add_argument('--extra', type=int, default=1)
    p.add_argument('--seed', type=int, default=0)
    p.add_argument('--policy', choices=('00','01','10','11'), default='01')
    p.add_argument('--override', type=int, choices=(0,1))
    args = p.parse_args()
    if args.verify:
        print(json.dumps(verify())); return
    env = PredictionWorld(args.accuracy, args.prize, args.extra, args.seed)
    print(json.dumps({'event': 'reset', 'observation': env.public()}))
    policy = tuple(map(int, args.policy))
    obs = env.commit(policy)
    print(json.dumps({'event': 'step', 'actions': {'policy': list(policy)}, 'observation': obs}))
    action = obs['committed_action'] if args.override is None else args.override
    out = env.step(action)
    print(json.dumps({'event': 'step', 'actions': {'action': action}, 'outcomes': out}))


if __name__ == '__main__':
    main()
