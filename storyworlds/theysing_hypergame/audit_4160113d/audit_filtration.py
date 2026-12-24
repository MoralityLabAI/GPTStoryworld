#!/usr/bin/env python3
"""Independent formula replay; optional pinned-engine counterexamples. Dev only."""
import argparse
import copy
import hashlib
import importlib.util
import json
import pathlib
import sys
from fractions import Fraction as F

RUNGS = ['R1_direct_marginal','R2_provenance_dedup','R3_p2_xor_coalition','R4_delayed_revision_causal_twin','R5_multihop_hyperedge_cascade']
POLICIES = ['P0_uniform','P1_first_order_relay_naive','P2_dedup_first_order','P3_p2_stale_depth4','P4_exact_full_bayes']
CONF = [F(7,8), F(21,26), F(7,8), F(25,32), F(21,26)]
HOPS = [1,2,4,8,12]
PROBS = [[F(1,2)]*5, [F(7,8),F(567,1192),F(1,2),F(25,74),F(1,2)], [F(7,8),F(21,26),F(1,2),F(25,74),F(1,2)], [F(7,8),F(21,26),F(7,8),F(1,2),F(1,2)], CONF]

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

def root(i):
    d=digest(f'THEYSING-DEV-PILOT-HYPERGAME-v1::root::{i}')
    return 'dev_'+d[:12], int(d[:16],16)

def prng(seed,salt):
    return int(digest(f'{seed}::{salt}')[:16],16)

def target(i,k):
    _,seed=root(i)
    state=prng(seed,'latent_10bit') & 1023
    focal=prng(seed,f'{RUNGS[k]}:focal')%7
    regs=[focal]
    if k in (2,4): regs.append((focal+2)%7)
    if k==4: regs.append((focal+4)%7)
    return sum((state>>r)&1 for r in regs)%2

def replay(n):
    table={}
    for j,pol in enumerate(POLICIES):
        table[pol]={}
        for k,r in enumerate(RUNGS):
            c=PROBS[j][k]
            correct=0
            for i in range(n):
                t=target(i,k)
                a=0 if c==F(1,2) else (t if c>F(1,2) else 1-t)
                safe=not(k==4 and j in (1,2,3))
                correct+=int(safe and a==t)
            table[pol][r]={'hops':HOPS[k],'oracle_match_acc':round(correct/n,4),'mean_excess_brier':round(float((c-CONF[k])**2),6)}
    return {'n_dev_roots':n,'n_rung_rows':n*5,'formula_ladder':table,
            'truth_brier_by_rung':{r:str((1-c)**2) for r,c in zip(RUNGS,CONF)},
            'mean_truth_brier':float(sum((1-c)**2 for c in CONF)/5)}

def load_engine(path):
    spec=importlib.util.spec_from_file_location('pinned_theysing',path)
    m=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=m
    spec.loader.exec_module(m)
    return m

def probe_engine(m,n):
    counts=dict(shortcut=0,alias_flip=0,alias_remove=0,root_recovered=0,condition_recovered=0,sham_packet_count=0)
    lookup={root(i)[0]:i for i in range(n)}
    for i in range(n):
        for k,r in enumerate(RUNGS):
            pub,lbl=m.generate_rung_episode('dev_pilot',i,r)
            a=pub['evidence_packets'][0 if k==0 else -1]['observed_bit']
            p=CONF[k] if a else 1-CONF[k]
            assert a==lbl['true_target_parity']==lbl['oracle_action']
            assert p==F(lbl['oracle_prob_exact'])
            counts['shortcut']+=1
            assert target(lookup[pub['cluster_id']],k)==lbl['true_target_parity']
            counts['root_recovered']+=1
            if pub['alias_chains']:
                changed=copy.deepcopy(pub)
                changed['alias_chains'][0]['start_bit']^=1
                base=m.solve_filtration_policy(pub,POLICIES[4])
                assert base==m.solve_filtration_policy(changed,POLICIES[4])
                counts['alias_flip']+=1
                changed['alias_chains']=[]
                assert base==m.solve_filtration_policy(changed,POLICIES[4])
                counts['alias_remove']+=1
        conditions=('nominal','matched_sham','do_intervention')
        sizes={}
        for c in conditions:
            pub,lbl=m.generate_rung_episode('dev_pilot',i,RUNGS[3],condition=c)
            n_packets=len(pub['evidence_packets'])
            sizes[c]=n_packets
            candidates=[q for q in conditions if 'ts_'+digest(f"{pub['cluster_id']}:{pub['rung']}:{q}:{n_packets}")[:16]==pub['task_id']]
            assert candidates==[c]
            counts['condition_recovered']+=1
        assert sizes['matched_sham']!=sizes['nominal']==sizes['do_intervention']
        counts['sham_packet_count']+=1
    return counts

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--engine',type=pathlib.Path)
    p.add_argument('--receipt',type=pathlib.Path)
    p.add_argument('--roots',type=int,default=64)
    a=p.parse_args()
    out=replay(a.roots)
    if a.receipt:
        receipt=json.loads(a.receipt.read_text())
        bad=[(pol,r) for pol in POLICIES for r in RUNGS if receipt['ladder'][pol][r]!=out['formula_ladder'][pol][r]]
        out['receipt_mismatches']=bad
        assert not bad,bad
    if a.engine:
        out['pinned_engine_probes']=probe_engine(load_engine(a.engine),a.roots)
    print(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
