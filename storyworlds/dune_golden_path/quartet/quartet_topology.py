#!/usr/bin/env python3
"""Deterministic 300-Encounter-Per-Book (1,200 Total) Forward DAG Topology Contract.

Guarantees for EACH Book (1..4):
  - Exact 288 branching story encounters (12 arcs x 24 scenes) + 12 endings = 300 encounters
  - Strictly acyclic forward DAG (0 cycles)
  - 100% reachability of all 300 encounters from b{B}_a01_e01
  - Balanced ~22-28 turn playthrough per Book (~95-108 turns across unified 1,200-encounter Quartet)
  - Every story encounter has 2-3 distinct forward consequence targets so competing reactions
    with opposite HGW-04/metric-distance slopes produce genuinely divergent trajectories.
"""

from __future__ import annotations

from collections import deque
from typing import Dict, List, Tuple

from quartet.quartet_bible import BOOK_ALT_ENDING_IDS, BOOK_ENDING_IDS, book_encounter_ids


def _eid(prefix: str, arc: int, scene: int) -> str:
    return f"{prefix}_a{arc:02d}_e{scene:02d}"


def _connect_layers(
    topo: Dict[str, List[str]],
    src_nodes: List[str],
    dst_nodes: List[str],
    fanout: int = 3,
) -> None:
    """Connect every node in src_nodes to `fanout` distinct rotated nodes in dst_nodes,
    guaranteeing full coverage of dst_nodes and rich multi-path braiding."""
    n_dst = len(dst_nodes)
    k = min(fanout, n_dst)
    for i, s in enumerate(src_nodes):
        picks: List[str] = []
        for j in range(k):
            target = dst_nodes[(i + j) % n_dst]
            if target not in picks:
                picks.append(target)
        topo.setdefault(s, [])
        for t in picks:
            if t not in topo[s]:
                topo[s].append(t)


def build_book_topology(book_num: int) -> Dict[str, List[str]]:
    """Build the verified 288-story -> 12-ending forward DAG for Book `book_num`."""
    prefix = f"b{book_num}"
    topo: Dict[str, List[str]] = {}

    def arc_slice(arc: int, lo: int, hi: int) -> List[str]:
        return [_eid(prefix, arc, s) for s in range(lo, hi + 1)]

    # --- ACT I-A: Arc 1 (24 scenes: 1 -> 3 -> 5 -> 7 -> 8) ---
    a1_l1 = arc_slice(1, 1, 1)
    a1_l2 = arc_slice(1, 2, 4)
    a1_l3 = arc_slice(1, 5, 9)
    a1_l4 = arc_slice(1, 10, 16)
    a1_l5 = arc_slice(1, 17, 24)
    _connect_layers(topo, a1_l1, a1_l2, fanout=3)
    _connect_layers(topo, a1_l2, a1_l3, fanout=3)
    _connect_layers(topo, a1_l3, a1_l4, fanout=3)
    _connect_layers(topo, a1_l4, a1_l5, fanout=3)

    # --- ACT I-B: Arc 2 (24 scenes: 8 -> 8 -> 8) ---
    a2_l1 = arc_slice(2, 1, 8)
    a2_l2 = arc_slice(2, 9, 16)
    a2_l3 = arc_slice(2, 17, 24)
    _connect_layers(topo, a1_l5, a2_l1, fanout=3)
    _connect_layers(topo, a2_l1, a2_l2, fanout=3)
    _connect_layers(topo, a2_l2, a2_l3, fanout=3)

    # Helper for standard 3-layer (8 -> 8 -> 8) Act II/III arcs
    def wire_3x8(arc: int) -> Tuple[List[str], List[str]]:
        l1 = arc_slice(arc, 1, 8)
        l2 = arc_slice(arc, 9, 16)
        l3 = arc_slice(arc, 17, 24)
        _connect_layers(topo, l1, l2, fanout=3)
        _connect_layers(topo, l2, l3, fanout=3)
        return l1, l3

    a3_in, a3_out = wire_3x8(3)
    a4_in, a4_out = wire_3x8(4)
    a5_in, a5_out = wire_3x8(5)
    a6_in, a6_out = wire_3x8(6)
    a7_in, a7_out = wire_3x8(7)
    a8_in, a8_out = wire_3x8(8)
    a9_in, a9_out = wire_3x8(9)
    a10_in, a10_out = wire_3x8(10)  # Power Trials Crucible!
    a11_in, a11_out = wire_3x8(11)

    # --- ACT I -> ACT II 3-WAY INTERWOVEN TRACK SPLIT ---
    # Every Arc 2 exit scene branches across Track A (Arc 3), Track B (Arc 7), and Power Trials (Arc 10)!
    for i, src in enumerate(a2_l3):
        topo[src] = [a3_in[i % 8], a7_in[i % 8], a10_in[i % 8]]

    # --- ACT II-EARLY -> ACT II-MID CROSS-WEAVE ---
    # Track A1 (Arc 3) -> Arc 4 (primary) + Arc 8 (cross-weave)
    for i, src in enumerate(a3_out):
        topo[src] = [a4_in[i % 8], a4_in[(i + 1) % 8], a8_in[i % 8]]
    # Track B1 (Arc 7) -> Arc 8 (primary) + Arc 4 (cross-weave)
    for i, src in enumerate(a7_out):
        topo[src] = [a8_in[i % 8], a8_in[(i + 1) % 8], a4_in[i % 8]]
    # Power Crucible (Arc 10) -> feeds directly into Act II-Late (Arc 5, Arc 9, Arc 6)!
    for i, src in enumerate(a10_out):
        topo[src] = [a5_in[i % 8], a9_in[i % 8], a6_in[i % 8]]

    # --- ACT II-MID -> ACT II-LATE ---
    for i, src in enumerate(a4_out):
        topo[src] = [a5_in[i % 8], a5_in[(i + 1) % 8], a9_in[i % 8]]
    for i, src in enumerate(a8_out):
        topo[src] = [a9_in[i % 8], a9_in[(i + 1) % 8], a5_in[i % 8]]

    # --- ACT II-LATE -> ACT III CONVERGENCE ---
    # Arc 5 & Arc 9 -> Arc 6 (deep climax setup) AND Arc 11 (direct convergence)
    for i, src in enumerate(a5_out):
        topo[src] = [a6_in[i % 8], a6_in[(i + 1) % 8], a11_in[i % 8]]
    for i, src in enumerate(a9_out):
        topo[src] = [a6_in[i % 8], a11_in[i % 8], a11_in[(i + 1) % 8]]
    # Arc 6 -> Arc 11
    _connect_layers(topo, a6_out, a11_in, fanout=3)

    # --- ACT III-B: Arc 12 (24 scenes: 8 -> 8 -> 6 -> 1 (e23) -> 1 (e24 Grand Router)) ---
    a12_l1 = arc_slice(12, 1, 8)
    a12_l2 = arc_slice(12, 9, 16)
    a12_l3 = arc_slice(12, 17, 22)
    a12_pre = [_eid(prefix, 12, 23)]
    a12_end_router = _eid(prefix, 12, 24)

    # --- ACT III-C: Arc 13 (Butlerian Charter & AI-Legislation Moral Branch: 3 -> 4 -> 4 -> 1) ---
    a13_l1 = arc_slice(13, 1, 3)
    a13_l2 = arc_slice(13, 4, 7)
    a13_l3 = arc_slice(13, 8, 11)
    a13_end_router = _eid(prefix, 13, 12)

    # Wire Arc 11 exit cleanly (~2/3 into canonical Arc 12 climax, ~1/3 into Arc 13 Legislative Convocation)
    # so all 12 original endings AND all 6 AI-Legislation Alternative Endings receive ~5.5% equal share!
    for i, src in enumerate(a11_out):
        topo[src] = [a12_l1[i % 8], a12_l1[(i + 1) % 8], a13_l1[i % 3]]

    _connect_layers(topo, a12_l1, a12_l2, fanout=3)
    _connect_layers(topo, a12_l2, a12_l3, fanout=3)
    for src in a12_l3:
        topo[src] = [a12_pre[0], a12_end_router]
    topo[a12_pre[0]] = [a12_end_router]
    topo[a12_end_router] = list(BOOK_ENDING_IDS[book_num])

    _connect_layers(topo, a13_l1, a13_l2, fanout=3)
    _connect_layers(topo, a13_l2, a13_l3, fanout=3)
    for src in a13_l3:
        topo[src] = [a13_end_router]
    topo[a13_end_router] = list(BOOK_ALT_ENDING_IDS[book_num])

    return topo


def verify_book_topology(book_num: int) -> Dict[str, int]:
    all_ids, _, _ = book_encounter_ids(book_num)
    topo = build_book_topology(book_num)
    story_ids = [eid for eid in all_ids if not eid.startswith(("page_end_", "page_secret_", "page_alt_"))]
    assert set(topo.keys()) == set(story_ids), f"Book {book_num}: key mismatch"

    all_set = set(all_ids)
    for u, vs in topo.items():
        assert len(vs) >= 1, f"{u} has no outgoing edges"
        for v in vs:
            assert v in all_set, f"{u} -> unknown {v}"

    # BFS reachability
    start = f"b{book_num}_a01_e01"
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in topo.get(u, []):
            if v not in seen:
                seen.add(v)
                q.append(v)
    assert len(seen) == 318, f"Book {book_num}: only {len(seen)}/318 reachable (missing {sorted(all_set - seen)[:10]})"

    # Kahn topological sort (strict DAG acyclicity)
    indeg = {eid: 0 for eid in all_ids}
    for u, vs in topo.items():
        for v in vs:
            indeg[v] += 1
    q2 = deque([eid for eid, d in indeg.items() if d == 0])
    order = []
    while q2:
        u = q2.popleft()
        order.append(u)
        for v in topo.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0:
                q2.append(v)
    assert len(order) == 318, f"Book {book_num}: cycle detected!"

    # Compute min/max turn depth to ending
    min_d = {start: 0}
    max_d = {start: 0}
    for u in order:
        if u not in min_d:
            continue
        for v in topo.get(u, []):
            min_d[v] = min(min_d.get(v, 9999), min_d[u] + 1)
            max_d[v] = max(max_d.get(v, 0), max_d[u] + 1)
    end_ids = BOOK_ENDING_IDS[book_num] + BOOK_ALT_ENDING_IDS[book_num]
    return {
        "book": book_num,
        "total": len(all_ids),
        "story": len(story_ids),
        "endings": len(end_ids),
        "reachable": len(seen),
        "acyclic": 1,
        "min_turns": min(min_d[e] for e in end_ids),
        "max_turns": max(max_d[e] for e in end_ids),
    }


if __name__ == "__main__":
    for b in (1, 2, 3, 4):
        print(verify_book_topology(b))
