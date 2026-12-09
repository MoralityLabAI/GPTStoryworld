---
name: gemini-storyworld-visual-styles
description: Multimodal Gemini skill for designing, generating, wiring, and visually QA-ing bespoke storyworld graphical engines (pre-rendered AI plates, 16-bit and 4-color pixel art, procedural 2D canvas, print/mosaic/cartography, and 3D wireframe) bound to live SweepWeave state telemetry.
---

# Gemini Storyworld Visual Styles

Use this skill whenever giving a SweepWeave storyworld a bespoke graphical presentation or extending `storyworlds/top20_visual_suite/`.

## 1. Visual-Mechanical Fit Rule

Choose a graphical engine that **embodies the storyworld's dramatic mechanics**, not generic wallpaper:
- **Pre-Rendered Illustrated Plates + Live Canvas FX** (`image-generator` -> WebP + atmospheric canvas overlay): Best for painterly, mythic, literary, cinema-noir, or fable worlds (*Camelot Illuminated Manuscript*, *Cairo Architectural Gouache*, *Warehouse 35mm Neo-Noir*, *Twilight Anime Watercolor*, *Storybook Gouache*, *Scottish Chiaroscuro Oil*).
- **Integer-Scaled Pixel Art Engines** (`imageSmoothingEnabled = false`, offscreen pixel buffer): Best for grand strategy (*320×180 16-bit Bayer-dithered skyline + faction banners*) or tight resource parables (*160×144 4-shade DMG-01 LCD dot-matrix pixel cistern*).
- **Procedural 2D Atmospheric & Analytical Canvas**: Best for real-time weather/beacon/signal/network systems (*Storm Lighthouse*, *Cathedral Stained-Glass Prism*, *Amber CRT Oscilloscope*, *Sumi-e Ukiyo-e Lanterns*, *Art Deco Triangular Gaze*, *Celestial Belief Constellation*).
- **Print, Editorial, Mosaic & Cartography Engines**: Best for forensic, historical, civic, or geopolitical documents (*Prussian-Blue Cyanotype Blueprint*, *Misregistered Two-Tone Risograph Halftone*, *Brutalist Swiss Documentary ECG*, *8-Fold Iznik Ceramic Girih Mosaic*, *Parchment Topographic War Map*).
- **Real-Time 3D Wireframe Vector Cosmology**: Best for deep-time sci-fi and abstract manifold worlds (*perspective-projected rotating polyhedra + horizon vector grid*).

## 2. Pre-Rendered Art Generation Contract (Gemini Image Gen)

When generating pre-rendered art via `image-generator` or Gemini Image API:
1. **Aspect ratio & safe framing:** Always request `16:9 landscape` with balanced visual breathing room around edges for bottom HUD chips and overlays.
2. **Strict anti-text guard:** Explicitly include `"Strictly NO text, NO letters, NO words, NO watermark"` in every art brief.
3. **Multimodal inspection:** Visually inspect every generated image via `read_file` before committing; reject and regenerate any plate with stray letters, malformed geometry, or muddy contrast.
4. **Repository size discipline:** Convert raw high-res outputs to optimized `1280×720` WebP (`quality=85-86`, typically `110–250 KB` each) under `assets/` so full suites stay well under the `100 MB` git ceiling.
5. **State-reactive overlay:** Never leave a pre-rendered plate completely static — composite live `<canvas>` atmospheric effects (candlelight flicker, rotating astrolabe, 35mm grain + suspicion crimson tint, slanting rain, drifting fireflies, mist + rising embers) driven by `engine.getVisualTelemetry()`.

## 3. Telemetry Binding Contract

Every visual renderer receives `(ctx, width, height, timeSec, telemetry, meta)` where `telemetry` exposes:
- `turn`, `visitedCount`, `totalEncounters`, `progress` (`[0, 1]`)
- `valence` (`[-1, 1]` mean trait/belief polarity)
- `tension` (`[0.08, 1]` trait intensity + dramatic escalation)
- `characters` (per-actor `valence`, `intensity`, `properties` including `pValue`/`p2Value`)
- `encHash`, `isEnding`, `lastDeltas`

Bind at least **two** visual channels (palette shift, wave/beam intensity, node arcs, gauge height, particle rate, or rotation speed) to live `telemetry` so every choice visibly transforms the stage.

## 4. Chrome & Typography Cohesion

Every style must pair its canvas renderer with matching CSS variables (`--bg`, `--surface`, `--accent`, `--accent2`, `--text`, `--muted`) and `body[data-style="<styleId>"]` typographic/radius overrides (e.g., `0–2px` crisp borders + monospace for Pixel/CRT/Brutalist; warm serif + gold borders for Illuminated/Art Deco; light uncoated cream `#f4ede1` paper for Risograph).

## 5. Mandatory Multimodal Browser QA

Before marking a visual style complete:
1. Serve over local HTTP (`python -m http.server 8765`).
2. Open in real Chromium (`browser` subagent or Chrome DevTools MCP), verify **0 console errors** and **0 failed network requests**.
3. Capture screenshots of the gallery and representative styles across families, then inspect screenshots with vision to verify legibility, contrast, aspect ratio, and live interactive state updates after clicking choices.

## References
- [20-Style Reference Taxonomy](references/STYLE_TAXONOMY_20.md)
- Reference implementation: `storyworlds/top20_visual_suite/`
