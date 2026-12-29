# Gemini Storyworld Skills (`gemini-skills/`)

A unified, portable, multimodal upgrade of GPTStoryworld's storyworld authoring, visual-stage design, compact GDK/Flash iteration, hypergame reasoning-rollout, and diplomacy/moral-quandary skills — engineered specifically for **Gemini models (Gemini 2.5 / 3 / 4 Pro, High, and Flash)**, **Antigravity**, and **Gemini CLI**.

## What Changed vs `claude-skills/` and `codex-skills/`

| Dimension | Legacy `claude-skills/` & `codex-skills/` | Upgraded `gemini-skills/` |
|---|---|---|
| **Paths** | Hardcoded Windows/WSL absolute checkout paths | 100% repo-relative portable commands (`git rev-parse --show-toplevel`) |
| **Context Strategy** | Fragmented between 8K micro-cards and legacy v4 JSON | Dual-mode: Gemini 1M+ whole-world SWMD coherence audits *and* Flash/GDK 8K encounter-card mode |
| **Visual Presentation** | Single default reader or ad-hoc CSS | First-class multimodal **20-style visual stage skill** (Pre-Rendered AI plates + WebP, Pixel Art, 2D Canvas, Print/Mosaic/Map, 3D Wireframe) bound to live SweepWeave telemetry |
| **Schema & Playability** | Missed stage-2 repair loops & all-gated-option softlocks | Enforces 2-stage validator repair, `text_script` materialization, spool population, and unconditional-option softlock prevention |
| **Reasoning & Evals** | Split across `hyperworld-builder`, `SW-PROV`, `HGW-04/05`, `Gemini Carbon` | Unified `hyperworld-reasoning-rollouts` skill mapping `R1..R5` rungs directly to Gemini thinking budgets + `EvalMath` power preflight |
| **Verification** | Schema-only or manual checklist | Automated Python validator + Monte Carlo 0-dead-end gate + real Chromium multimodal visual QA |

## Included Skills

| Skill | Path | Best Gemini Tier | Purpose |
|---|---|---|---|
| `gemini-storyworld-building` | [storyworld-building/SKILL.md](storyworld-building/SKILL.md) | Pro / High | Whole-world SweepWeave 0.1.9 authoring, repair, SWMD prose patching, balancing & browser QA |
| `gemini-storyworld-visual-styles` | [storyworld-visual-styles/SKILL.md](storyworld-visual-styles/SKILL.md) | Pro + Image Gen + Flash QA | Designing & verifying bespoke pre-rendered, pixel-art, canvas, print, mosaic & 3D visual stages |
| `gemini-small-storyworld-builder` | [small-storyworld-builder/SKILL.md](small-storyworld-builder/SKILL.md) | Flash / Flash-Lite / Local GDK | Bounded-context (`<=8K`) encounter-card authoring, GDK MCP loop & Camelot/FLM schema repair |
| `gemini-hyperworld-reasoning-rollouts` | [hyperworld-reasoning-rollouts/SKILL.md](hyperworld-reasoning-rollouts/SKILL.md) | Pro / High (Thinking Sweeps) | Exact `2^10` rational filtration hyperworlds, `R1..R5` thinking-budget rungs, `HGW-03/04/05` & `EvalMath` |
| `gemini-stagecraft-constraint-storyworlds` | [stagecraft-constraint-storyworlds/SKILL.md](stagecraft-constraint-storyworlds/SKILL.md) | Pro / High / Flash | Spool-gate theatrical constraint lattices `(G, T, K, W)`, exact primal treewidth, counterfactual repair & `MAM-02` |
| `gemini-diplomacy-and-moral-quandaries` | [diplomacy-and-moral-quandaries/SKILL.md](diplomacy-and-moral-quandaries/SKILL.md) | Pro / High | Multi-actor diplomacy, betrayal/hysteresis, constitutional alignment & JS-vs-native parity |
| `storyworld-lean-verifier` | [storyworld-lean-verifier/SKILL.md](storyworld-lean-verifier/SKILL.md) | Pro / High / Flash | Lean 4 Hilbert/Dirac metric model, skills & standards formalization, and automated storyworld-to-Lean thoroughness proof generator |

## Verify the Skills Suite & Preflight Any Storyworld

```bash
# Audit skill frontmatter, portability (zero hardcoded paths), links & 20-style sync
python gemini-skills/scripts/audit_gemini_skills.py

# First-pass storyworld preflight (schema, text_script, spools, softlocks, mojibake, template leaks, 100-run rehearsal)
python gemini-skills/scripts/preflight_first_pass.py <world.json> --runs 100

# Run full Gemini skills & preflight regression test suite
python -m unittest discover -s gemini-skills/tests -p "test_*.py" -v
```
