# Normal grid support measurements for [OrcaSlicer #18103](https://github.com/OrcaSlicer/OrcaSlicer/pull/18103)

[Three synthetic 3MF projects and generator](support-models.zip) · [Settings and layout instructions](README-fixtures.md) · [All 168 observations](samples.csv) · [Medians and ranges](ranges.md) · [Support extrusion measurements](extrusion.json)

The ZIP contains a 4×4 plate of distinct objects, a 208 mm canopy, and a six-arm rack with 30 openings. Extract the ZIP and use the supplied 3MFs directly. To regenerate them, copy models.py and settings.json to an empty directory and run `python3 models.py settings.json`. Compare the output against models.sha. The fourth input, Panda Folding Fan, is identified by SHA-256 in the data and is not redistributed.

**Override the project defaults before slicing.** Keep the saved layout on a 220 × 220 mm K1C plate. Use Generic PLA, a 0.4 mm nozzle, 0.24 mm layers, 0.20 mm first layer, two walls, 15% infill and normal (auto) grid supports. The full plate produces 16 independent support generation calls. Its largest contour grid is 128×128. The canopy produces a 534×534 grid. The measured contour pitch was about 0.410 mm.

## Method

Apple M6, macOS 27, Apple Clang 21, arm64 -O3. This isolates three SupportGridPattern routines within one local patched OWzx engine based on OrcaSlicer v2.5.3 (40c05129). Other engine changes were held constant. Baseline uses the original routines, pr_neon uses the [b2c7663 changes](https://github.com/OrcaSlicer/OrcaSlicer/pull/18103/files), and pr_fallback disables the explicit NEON loop at compile time. The measured totals apply to this local CLI. Upstream builds can use the same projects to check the effects independently.

For each input and mode, one warm-up per variant (round 0) preceded six rounds covering all six permutations. Each observation used a fresh process. No samples were discarded. Compare the medians of rounds 1–6 for each variant. Time saved is 100 × (1 − variant median / baseline median).

- In samples.csv use mode=wall for full-process wall_ms, including launch, import, slicing, export and exit. Position is zero-based within each round.
- Use mode=profile for separate instrumented measurements in milliseconds. span covers the first entry to last exit of support generation. G sums support generation calls, D dilation, S seed fill, C contour extraction. Counts are per slice. Calls overlap across threads and G includes the helpers. Do not add these values to infer wall time.
- The grid CSVs give call counts per slice. C param is fill_holes, S param is oversampling. Only C records the pixel pitch in scaled units.
- Support share is positive XY extrusion length attributed to support and support interface divided by total positive XY extrusion length, with relative E. The projects were sliced, not physically printed.
- input, exe, sha, stable and executable are SHA-256 hashes of the input, CLI, raw G-code, G-code after removing the generation timestamp line contents, and executable commands. Commands are stripped of semicolon comments and outer whitespace, empty lines skipped, joined by LF. Each input has one stable hash and one executable hash across all 42 runs.
