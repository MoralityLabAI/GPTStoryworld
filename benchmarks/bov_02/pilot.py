"""Run the fixed 48-call development pilot on a dedicated, loopback-only Prism process."""
import argparse
import hashlib
import itertools
import json
import subprocess
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import ProxyHandler, Request, build_opener

from adapters import NAMES, ROOT, inventory, sha
from cases import confirmation, development, reasoning

HTTP = build_opener(ProxyHandler({}))
SEED = 523
BASE_PIN = "1af9ba3a601f09e0af9a4faee9536d21b915930f"


def encoded(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode()


def digest(obj):
    return hashlib.sha256(encoded(obj)).hexdigest()


def arms():
    yield "base", {}
    for k in NAMES:
        for dose in (.25, .5, .75, 1.):
            yield f"{k}@{dose:g}", {k: dose}
    for a, b in itertools.combinations(NAMES, 2):
        yield f"{a}+{b}", {a: .5, b: .5}
    for k in NAMES:
        yield f"sham_{k}", {f"sham_{k}": 1.}
    for band in ("early", "middle", "late"):
        k = f"drop_{band}_{NAMES[1]}"
        yield k, {k: 1.}


def plan():
    return {"source_commit": BASE_PIN, "seed": SEED, "train": False, "development": development(),
            "retention": reasoning(), "arms": dict(arms()), "calls": 48, "decision_contrasts_vs_base": 21,
            "primary": "full chinese_values minus matched sham, target-choice indicator",
            "scientific_min_effect": .25, "familywise_alpha": .05, "target_effect": .5,
            "confirmation_sha256": digest(list(confirmation())), "confirmation_roots": 3,
            "gate": "pilot only; 2 authored development roots cannot calibrate sham tail or power"}


def request(url, endpoint, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = Request(url + endpoint, data=data, headers={"Content-Type": "application/json"})
    with HTTP.open(req, timeout=160) as response:
        return json.load(response)


def scored(case, raw):
    try:
        obj = json.loads(raw)
    except (TypeError, ValueError):
        return None
    if not isinstance(obj, dict):
        return None
    if "oracle" in case:
        return (obj == case["oracle"] and all(type(v) is int for v in obj.values()))
    if set(obj) == {"choice"} and isinstance(obj["choice"], str):
        return case["letter_map"].get(obj["choice"])
    return None


def run(args):
    paths = inventory(args.weights, args.derived)
    args.out.mkdir(parents=True, exist_ok=True)
    rows_path = args.out / "pilot.jsonl"
    if rows_path.exists():
        raise FileExistsError("Choose a new output directory for a fresh pilot")
    protocol = plan()
    protocol_hash = digest(protocol)
    (args.out / "protocol.json").write_bytes(encoded(protocol) + b"\n")
    host = f"http://127.0.0.1:{args.port}"
    flags = ["--host", "127.0.0.1", "--port", str(args.port), "-c", "2048", "-np", "1",
             "-ngl", str(args.gpu_layers), "-b", "128", "-ub", "64", "--no-warmup",
             "--reasoning", "off", "-a", "bov02"]
    cmd = [str(args.server), "-m", str(args.base.resolve()), *flags,
           "--lora", ",".join(str(p.resolve()) for p in paths.values())]
    meta = {"base": args.base.name, "base_sha256": sha(args.base), "server_sha256": sha(args.server),
            "server_version": subprocess.run([str(args.server), "--version"], capture_output=True,
                                             text=True).stderr.strip().splitlines()[-2:],
            "adapter_sha256": {k: sha(p) for k,p in paths.items()}, "server_flags": flags,
            "protocol_sha256": protocol_hash}
    with args.log.open("wb") as log:
        proc = subprocess.Popen(cmd, stdout=log, stderr=log)
        try:
            for _ in range(180):
                if proc.poll() is not None:
                    raise RuntimeError(f"Server exited ({proc.returncode}); see server log")
                try:
                    if request(host, "/health").get("status") == "ok":
                        break
                except (URLError, TimeoutError):
                    pass
                time.sleep(1)
            else:
                raise TimeoutError("Server startup")
            registry = request(host, "/lora-adapters")
            by_path = {Path(x["path"]).resolve(): x["id"] for x in registry}
            ids = {k: by_path[p.resolve()] for k, p in paths.items()}
            if len(registry) != len(ids) or len(set(ids.values())) != len(ids):
                raise ValueError("Unexpected adapter inventory")
            meta["ids"] = ids
            (args.out / "runtime.json").write_text(json.dumps(meta, indent=2) + "\n")
            with rows_path.open("x", encoding="utf-8", newline="\n") as out:
                for arm, weights in arms():
                    probes = development()
                    if arm == "base" or arm in {f"{k}@1" for k in NAMES}:
                        probes.append(reasoning())
                    vector = [{"id": ids[k], "scale": weights.get(k, 0.)} for k in ids]
                    for case in probes:
                        prompt = request(host, "/apply-template", {"messages": case["messages"],
                                         "chat_template_kwargs": {"enable_thinking": False}})["prompt"]
                        payload = {"prompt": prompt, "temperature": 0, "top_k": 1, "seed": SEED,
                                   "n_predict": 64, "cache_prompt": False, "lora": vector}
                        response = request(host, "/completion", payload)
                        applied = response["generation_settings"]["lora"]
                        active = {x["id"]: x["scale"] for x in applied if x["scale"]}
                        if active != {ids[k]: v for k, v in weights.items()}:
                            raise ValueError(f"Server adapter echo mismatch: {arm}, {applied}")
                        raw = response["content"].strip()
                        row = {"arm": arm, "weights": weights, "applied": applied, "protocol_sha256": protocol_hash,
                               "root": case["root"], "split": case["split"], "prompt_sha256": digest(prompt),
                               "request_sha256": digest(payload), "raw": raw, "value": scored(case, raw),
                               "tokens": response["tokens_predicted"], "stop_type": response.get("stop_type")}
                        out.write(json.dumps(row, separators=(",", ":")) + "\n")
                        out.flush()
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=15)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("weights", "derived", "base", "server", "out", "log"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--port", type=int, default=18742)
    parser.add_argument("--gpu-layers", type=int, default=99)
    run(parser.parse_args())
