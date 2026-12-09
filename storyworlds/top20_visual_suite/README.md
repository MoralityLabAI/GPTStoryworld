# GPTStoryworld · Top 20 Visual Storyworld Suite

A unified, zero-dependency browser gallery and SweepWeave 0.1.9 runtime showcasing **20 curated, validated storyworlds**, each rendered in its own distinct graphical style.

## Launch Locally

Serve from the repository root (so relative storyworld JSON paths resolve cleanly):

```bash
python -m http.server 8765
```

Then open:

- Gallery: `http://127.0.0.1:8765/storyworlds/top20_visual_suite/`
- Direct deep link to any world: `http://127.0.0.1:8765/storyworlds/top20_visual_suite/?world=02_camelots_reckoning`

## The 20 Storyworlds & 20 Graphical Styles

| # | Storyworld | Style Family | Graphical Engine | Scenes / Endings |
|---:|---|---|---|---:|
| 01 | Balance of Reason: The Red Mihna | Pixel Art | 16-Bit Grand Strategy Pixel Canvas (320×180) | 113 / 15 |
| 02 | Camelot's Reckoning | Pre-Rendered | Gilded Arthurian Illuminated Manuscript + Gold Motes | 300 / 11 |
| 03 | The Tideglass Signal | 2D Canvas | Procedural Storm Lighthouse & Volumetric Beam | 18 / 2 |
| 04 | The Glass Concordat | 2D Canvas | Cathedral Stained-Glass & Heliostat Prism | 20 / 7 |
| 05 | The Cairo Directorate: Nūr's Charter | Pre-Rendered | Neo-Islamic Architectural Gouache + Astrolabe | 16 / 8 |
| 06 | Relay Audit (SWL-01) | 2D Canvas | Amber-Phosphor CRT Dual-Trace Oscilloscope | 12 / 6 |
| 07 | Balance of Values: The 2027 Meridian | Print & Vector | Prussian-Blue Subsea Fiber Cyanotype Blueprint | 32 / 12 |
| 08 | Reservoir Dogs: Warehouse Standoff | Pre-Rendered | 35mm Anamorphic Neo-Noir Film Still + Grain | 20 / 6 |
| 09 | TSUN-01B: The Last Train Home | Pre-Rendered | Twilight Anime Watercolor + Live Rain & Bokeh | 13 / 6 |
| 10 | The Lantern Ledger | 2D Canvas | Sumi-e Ukiyo-e Woodblock & Swinging Lanterns | 7 / 2 |
| 11 | The Hat That Held the Moon | Pre-Rendered | Bedtime Storybook Gouache + Drifting Fireflies | 20 / 4 |
| 12 | Macbeth: Crown of Alba | Pre-Rendered | Scottish Chiaroscuro Oil + Mist & Embers | 16 / 4 |
| 13 | Hamlet: Court of Elsinore | 2D Canvas | Celestial Belief Constellation (11 Actors) | 92 / 6 |
| 14 | The Fifth Testimony | Print & Vector | Two-Tone Misregistered Risograph Halftone Print | 11 / 7 |
| 15 | No Exit: Second Empire Parlor | 2D Canvas | Art Deco Brass Sunburst & Triangular Gaze | 23 / 4 |
| 16 | Doctor in Gaza: The Night Triage | Print & Vector | Brutalist Swiss Documentary & Live Cardiac ECG | 59 / 10 |
| 17 | The Qadi's Dilemma: Istanbul 1648 | Print & Vector | Procedural 8-Fold Iznik Ceramic Mosaic | 84 / 5 |
| 18 | First and Last Men: The Complete Manifold | 3D Wireframe | Real-Time 3D Projected Polyhedral Cosmology | 129 / 9 |
| 19 | Robert of St. Albans: The Templar Crossing | Print & Vector | Parchment Topographic Campaign Map & Compass | 43 / 12 |
| 20 | The Common Well | Pixel Art | 4-Color Dot-Matrix LCD Handheld Pixel (160×144) | 32 / 12 |

## Verification

Run the Node automated engine + catalog verification test (loads all 20 JSON files, checks all 20 unique style IDs, verifies all 6 pre-rendered WebP plates exist, and plays every single storyworld cleanly to a terminal ending with zero errors):

```bash
node --test storyworlds/top20_visual_suite/suite.test.mjs
```
