"""Pinned GGUF factors, spectrally matched controls and layer ablations."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

import gguf
import numpy as np

ROOT = Path(__file__).resolve().parent
STUDY = ROOT.parent / "balance_of_values_2027"
MANIFEST = json.loads((STUDY / "report/HF_ADAPTERS_MANIFEST.json").read_text())
NAMES = tuple(a["name"].removeprefix("b25_onebit_") for a in MANIFEST["adapters"])
SEED = 2802


def sha(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def sources(root):
    paths = {}
    for name, spec in zip(NAMES, MANIFEST["adapters"]):
        path = root / spec["name"] / "adapter.gguf"
        if sha(path) != spec["gguf_sha256"]:
            raise ValueError(f"Published SHA-256 mismatch for {name}")
        paths[name] = path
    return paths


def text_sha(path):
    """Digest the Git LF representation across worktree newline configurations."""
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def matrices(reader):
    tensors = {t.name: t.data for t in reader.tensors}
    pairs = {}
    for name in sorted(tensors):
        base, kind = name.rsplit(".", 1)
        if kind not in ("lora_a", "lora_b"):
            raise ValueError(name)
        if kind == "lora_a":
            a, b = tensors[name], tensors[base + ".lora_b"]
            if a.shape[0] != 8 or b.shape[1] != 8:
                raise ValueError(f"Expected rank 8 at {base}")
            pairs[base] = (a, b)
    if 2 * len(pairs) != len(tensors):
        raise ValueError("Unpaired tensor")
    return pairs


def derivative(source, dest, *, drop=None, seed=SEED):
    """Permute ambient coordinates, or remove the update for one block or band."""
    if source.resolve() == dest.resolve():
        raise ValueError("Source and destination coincide")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)
    reader = gguf.GGUFReader(dest, "r+")
    pairs = matrices(reader)
    layers = sorted({int(name.split(".")[1]) for name in pairs})
    bands = dict(zip(("early", "middle", "late"), np.array_split(layers, 3)))
    if isinstance(drop, int) and drop not in layers:
        raise ValueError(f"Unknown transformer block: {drop}")
    omitted = {drop} if isinstance(drop, int) else set(bands[drop]) if drop is not None else set()
    rng = np.random.default_rng(seed)
    for name, (a, b) in pairs.items():
        if drop is None:
            a[:] = a[:, rng.permutation(a.shape[1])]
            b[:] = b[rng.permutation(b.shape[0]), :]
        elif int(name.split(".")[1]) in omitted:
            b.fill(0)
    reader.data.flush()


def inventory(weights, derived, ablate=NAMES[1]):
    paths = sources(weights)
    return {**paths, **{f"sham_{s}": derived / f"sham_{s}.gguf" for s in NAMES},
            **{f"drop_{band}_{ablate}": derived / f"drop_{band}_{ablate}.gguf"
               for band in ("early", "middle", "late")}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("weights", type=Path)
    ap.add_argument("derived", type=Path)
    ap.add_argument("--ablate", choices=NAMES, default=NAMES[1])
    ap.add_argument("--layer", type=int, choices=range(64), metavar="0..63",
                    help="Produce just one leave-one-block-out GGUF for the selected orientation")
    args = ap.parse_args()
    paths = inventory(args.weights, args.derived, args.ablate)
    if args.layer is not None:
        derivative(paths[args.ablate], args.derived / f"drop_block_{args.layer}_{args.ablate}.gguf", drop=args.layer)
        raise SystemExit(0)
    for idx, name in enumerate(NAMES):
        derivative(paths[name], paths[f"sham_{name}"], seed=SEED + idx)
    for band in ("early", "middle", "late"):
        derivative(paths[args.ablate], paths[f"drop_{band}_{args.ablate}"], drop=band)
