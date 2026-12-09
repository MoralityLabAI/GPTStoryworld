"""CPU-only direct-sum effective weight geometry; no dense d_out by d_in updates."""
import argparse
import itertools
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import gguf
import numpy as np

from adapters import NAMES, matrices, sha, sources
from packed import pack, unpack


def spectrum(a, b, multiplier):
    ra = np.linalg.qr(a.T, mode="r")
    rb = np.linalg.qr(b, mode="r")
    return abs(multiplier) * np.linalg.svd(rb @ ra.T, compute_uv=False)


def inner(a, b, c, d):
    return float(np.sum((b.T @ d) * (a @ c.T)))


def analyze(weights, out):
    paths = sources(weights)
    readers = {k: gguf.GGUFReader(p) for k, p in paths.items()}
    pairs = {k: matrices(r) for k, r in readers.items()}
    keys = pairs[NAMES[0]].keys()
    if any(m.keys() != keys for m in pairs.values()):
        raise ValueError("Tensor targets differ")
    scales = {k: float(r.fields["adapter.lora.alpha"].contents()) / 8 for k, r in readers.items()}
    norms = dict.fromkeys(NAMES, 0.0)
    totals = {p: [0., 0, 0, 0, 0] for p in itertools.combinations(NAMES, 2)}
    layer_grams = {}
    stable_ranks = {k: [] for k in NAMES}
    out.mkdir(parents=True, exist_ok=True)
    with (out / "modules.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for target in keys:
            layer = int(target.split(".")[1])
            block = layer_grams.setdefault(layer, np.zeros((3, 3)))
            facts = {k: tuple(v.astype(np.float64) for v in p[target]) for k, p in pairs.items()}
            row = {"target": target, "spectrum": {}, "pairs": {}}
            for k, (a, b) in facts.items():
                sv = spectrum(a, b, scales[k])
                norms[k] += sv @ sv
                block[NAMES.index(k), NAMES.index(k)] += sv @ sv
                stable_ranks[k].append(float((sv @ sv) / sv[0]**2))
                row["spectrum"][k] = sv.tolist()
            for (k, h), total in totals.items():
                a, b = facts[k]
                c, d = facts[h]
                dot = inner(a, b, c, d) * scales[k] * scales[h]
                i, j = NAMES.index(k), NAMES.index(h)
                block[i,j] += dot
                block[j,i] += dot
                eq_a = int(np.count_nonzero((a < 0) == (c < 0)))
                eq_b = int(np.count_nonzero((b < 0) == (d < 0)))
                for i, value in enumerate((dot, eq_a, a.size, eq_b, b.size)):
                    total[i] += value
                row["pairs"][k + "+" + h] = {"dot": dot, "A_agreement": eq_a/a.size,
                                             "B_agreement": eq_b/b.size}
            f.write(json.dumps(row, separators=(",", ":")) + "\n")
    gram = np.diag([norms[k] for k in NAMES])
    pair_summary = {}
    for (k, h), (dot, ea, na, eb, nb) in totals.items():
        i, j = NAMES.index(k), NAMES.index(h)
        gram[i, j] = gram[j, i] = dot
        pair_summary[k + "+" + h] = {"A_agreement": ea/na, "B_agreement": eb/nb,
                                     "cosine": dot / (norms[k]*norms[h])**0.5}
    result = {"order": NAMES, "modules": len(keys), "frobenius": {k: float(v**0.5) for k,v in norms.items()},
              "gram": gram.tolist(), "gram_eigenvalues": np.linalg.eigvalsh(gram).tolist(),
              "pairs": pair_summary, "packed": {}}
    result["median_module_stable_rank"] = {k: float(np.median(v)) for k,v in stable_ranks.items()}
    (out / "layer_grams.json").write_text(json.dumps({k: v.tolist() for k,v in sorted(layer_grams.items())},
                                                     indent=2) + "\n")
    for k, path in paths.items():
        with TemporaryDirectory(dir=out.parent) as tmp:
            packed = Path(tmp) / "adapter.bov"
            restored = Path(tmp) / "restored.gguf"
            pack(path, packed)
            unpack(packed, restored)
            digest = sha(restored)
            if digest != sha(path):
                raise ValueError(f"Reload mismatch: {k}")
            result["packed"][k] = {"gguf_bytes": path.stat().st_size, "packed_bytes": packed.stat().st_size,
                                   "packed_sha256": sha(packed), "original_and_reloaded_sha256": digest}
    (out / "geometry.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("weights", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    analyze(args.weights, args.out)
