# Reproducing BOV-02

Run from `benchmarks/bov_02` on the draft branch. The archived analysis and exports are readable without model access. Running the CPU weight checks requires the published adapter GGUFs. Replaying inference also requires the matching local base and a Prism server with per-request LoRA support.

## Environment and inputs

The measured run used Python 3.12.10, NumPy 2.5.4 and the `gguf-py` reader (package version 0.19.0) from llama.cpp commit `82dd9704742e8514088914b61d61fbcd35d599ee`. Set `PYTHONPATH` to that checkout's `gguf-py` directory or install the package from that directory. CPU geometry uses NumPy float64. One BLAS thread is sufficient. The inference host had a 16 GB RTX 5080 Laptop GPU. The full runtime receipt records the base and executable SHA-256 digests, server flags and ID-to-adapter mapping. Digest checks on legacy text use Git's LF representation.

Use an existing base at the hash in `receipts/runtime.json`. Set `BOV_WEIGHTS` to the directory containing the three `b25_onebit_*/adapter.gguf` folders, `BOV_BASE` to the MTP GGUF, `BOV_SERVER` to the Prism b12178 executable, and `BOV_SCRATCH` to a disposable work directory with at least 2 GB available beyond the existing model files. The adapter loader checks every source hash against the pinned upstream manifest. To obtain the published adapters on a new host, use:

```sh
hf download AlephFunk/bonsai25-27b-1bit-balance-of-values --revision 8c111eac478a3b6a324074a4712dfbb4f6fb2a0a --include '*/adapter.gguf' --local-dir "$BOV_WEIGHTS"
```

## Commands

These PowerShell commands use the environment variables above. The two downloaded scripts are dependency-free upstream audit tools. The gym verifies their SHA-256 digests before execution.

```powershell
$scratch = $env:BOV_SCRATCH
New-Item -ItemType Directory -Force $scratch | Out-Null
$env:OPENBLAS_NUM_THREADS = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$curator = Join-Path $scratch 'curate.py'
$planner = Join-Path $scratch 'preflight.py'
curl.exe -fsSL https://raw.githubusercontent.com/MoralityLabAI/DataGoblin/1661b14bd63d2ce47db8d912b24407343a7c22b1/src/datagoblin/hillclimb/curate.py -o $curator
curl.exe -fsSL https://raw.githubusercontent.com/MoralityLabAI/EvalMath/3c9afc089d4e3ef57b876d19952a270fe44944dc/skills/evalmath-mechinterp-power/scripts/preflight.py -o $planner

python geometry.py $env:BOV_WEIGHTS "$scratch/geometry"
python adapters.py $env:BOV_WEIGHTS "$scratch/derived"
python duganism.py
python datasets.py
python audit.py $env:BOV_WEIGHTS "$scratch/derived" $curator $planner
python -m unittest discover -s . -p test_gym.py -v
```

`geometry.py` writes all singular values, per-module sign statistics, 64 block Gram matrices and the global matrix. It packs and reloads each adapter in a temporary directory. Compare the new geometry to `receipts/geometry.json` within float64 tolerance and the six packed/original SHA-256 fields exactly. `duganism.py`, `datasets.py` and `audit.py` rebuild their checked-in outputs from the archived source judgments and pilot. The curator must admit 59 candidates and reject all 72 quarantined rows. The official planner's strict exit code 2 is the expected pilot-only verdict.

To replay the fixed pilot separately, choose a new output directory. The runner starts and stops its own loopback server, keeps the seed and greedy decoding fixed, disables thinking, and checks the scale vector returned by each completion. A fresh run uses 48 requests. `--gpu-layers` controls offload and defaults to 99. The `runtime.json` receipt records the actual setting. Each raw row identifies its protocol, rendered prompt and request by hash. The exact messages and option keys are in `protocol.json`; prompt hashes use the canonical JSON encoding of the rendered string. Prism server IDs may differ across startups.

```powershell
python pilot.py $env:BOV_WEIGHTS "$scratch/derived" $env:BOV_BASE $env:BOV_SERVER "$scratch/fresh-pilot" "$scratch/server.log"
python -c "import sys; from pathlib import Path; from datasets import verified_pilot; a=verified_pilot(Path(sys.argv[1]))[1]; b=verified_pilot(Path('receipts'))[1]; print('matched scored rows',sum(a[k]['value']==b[k]['value'] for k in b),'/',len(b))" "$scratch/fresh-pilot"
```

The first startup attempt in this study timed out before a completion. The measured run used a 128-token batch, 64-token microbatch and disabled warmup. All 48 model responses in the published pilot came from that single completed run.

To construct a single-block ablation, set `--ablate` to a published orientation name and `--layer` to a block index from 0 to 63. For example:

```powershell
python adapters.py $env:BOV_WEIGHTS "$scratch/single-block" --ablate third_worldist --layer 42
```

The matched sham for each adapter independently permutes each B matrix's output coordinates and each A matrix's input coordinates, using NumPy's default generator with seeds 2802, 2803 and 2804 in manifest order. Its effective update is PΔQ for permutation matrices P and Q. It has the same singular spectrum and Frobenius norm as its source on every target. Dropping a layer zeros B in that block and preserves its GGUF layout. To make a pair, set both request-local coefficients to 0.5 as in `pilot.arms`. This sums the two effective updates and preserves their separate factorizations.

## BOVPACK1 wire format

Each published F32 factor has one strictly positive magnitude. Store that magnitude once per tensor plus one sign bit per scalar. The stream preserves GGUF metadata, inter-tensor gaps, padding and trailing bytes. Integers and floating-point scalars below are little-endian.

1. Eight ASCII bytes `BOVPACK1` followed by a uint32 tensor count.
2. One record per tensor, in ascending original data-offset order. The record starts with uint64 preceding-gap length, uint64 element count and float32 positive magnitude. Next come the exact preceding gap bytes, including the original GGUF header for the first record. Then come ceil(element count / 8) sign bytes, least significant bit first. A set bit represents the negative magnitude. Elements follow on-disk order.
3. Copy the remaining original GGUF bytes verbatim. Use the published digest to verify integrity after unpacking.

Each 217,634,432-byte GGUF becomes 6,870,284 bytes (31.68× smaller). The actual sign payload is 54,394,880 bits. Header, magnitude, framing and preserved GGUF bytes account for the remaining space. All three complete reconstructed GGUF byte streams matched their published hashes, which verifies every scalar and metadata field. The packed transport expands to GGUF for runtime use.

```powershell
python packed.py pack "$env:BOV_WEIGHTS/b25_onebit_american_values/adapter.gguf" "$scratch/american.bov"
python packed.py unpack "$scratch/american.bov" "$scratch/american-reloaded.gguf"
Get-FileHash "$scratch/american-reloaded.gguf" -Algorithm SHA256
```

## Reading the receipts

| File | Verification |
|---|---|
| [protocol](receipts/protocol.json), [runtime](receipts/runtime.json), [raw rows](receipts/pilot.jsonl) | Same prompt and base, fixed interventions, recorded server echoes |
| [global](receipts/geometry.json), [layer](receipts/layer_grams.json), [module](receipts/modules.jsonl) | Low-rank products, spectra, sign overlap and byte-exact packed reload |
| [controls](receipts/control_audit.json), [pilot summary](receipts/pilot_summary.json) | Actual sham spectra, deleted modules, full decision table and pair interactions |
| [Duganism](receipts/duganism.json) | Expected-by-observed counts with explicit invalid column and class denominators |
| [custody](receipts/custody.json) | Upstream DataGoblin ingestion, complete quarantine rejection and fixture digest |
| [resolution](receipts/preflight.json) | Official EvalMath verdict and independent-root requirements |
