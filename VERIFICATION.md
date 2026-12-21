# Verification notes and failure log

## One run, one set of checks

`run_all.py` is the only entry point. The Colab notebook calls the same file. Every run executes the same 51 checks and the same reference comparison; nothing is optional, skipped or environment-dependent. **Correction of the A3 record:** the A3 GeoPandas cross-check was never run in any recorded run. A3 reported it both as "skipped in the recorded run" and as "runs in Colab / pending". Its correct status was *not run*. A4 replaces it with the grid re-measurement below, which runs in every environment (see F2).

| Group | Checks | How the expected value was set |
|---|---|---|
| A3 internal geometry checks | 25 (`n` = 1–25) | Set before running: scenario count, six seat areas, six fit checks, seven band shares / overlaps calculated by hand, three range checks, sweep range, S1 width range. Not all 25 are hand calculations; several are structural |
| Independent re-measurement | 1 (`G`) | All 36 scenarios re-measured by counting 1 cm grid cells (numpy) instead of interval arithmetic. Expected: identical, and S2 / east / w = 1.50 m = 0.30 m² |
| A4 window-size test | 13 (`W1`–`W13`) | Set before running: row count; W = 6.0 m reproduces A3 exactly under both rules; four 5 × 5 m cases; offset rule at every size; north-edge symmetry; two north-edge limit cases; perpendicular seat never passes all widths |
| A4 site windows | 12 (`S1`–`S12`) | Garden frame angle and extent from the DXF vertex list; coordinate round trip; six windows found, all sides ≥ 2.0 m; **raster-free check** that each window is inside the garden and ≥ 0.23 m from every mapped segment (0.30 m minus half a raster cell); offset range in a 6.0 m window = A3 sweep; s = 70 % range by hand; minimum depths 2.65 m and 2.50 m. Written after a first exploratory run of the window drawing (1 Dec 2026); the seat-test values come from earlier hand calculation |
| Reproduction | 4 tables | `a3_scenarios.csv` (36 scenarios), `a4_window_size.csv` (504 scenarios), `a4_site_results.csv` (24 window × edge combinations) and `a4_site_sensitivity.csv` (54 rows) compared with `reference/`, tolerance 0.01 |

What the counts mean: the 36 and 504 rows are single evaluations (one placement, one width, one edge). The 84 offset-rule rows and the 24 site rows are **combinations**: each summarises 3 widths, and each site row also sweeps seat positions and tests 2 values of s. They are not comparable to the 36 or 504 scenarios.

## Recorded runs

Three kinds of run are kept apart. Only the third is independent of Claude's environment; the peer rows record that three other people have rerun it.

| Kind | Date | Where | Version | Result |
|---|---|---|---|---|
| 1. Development folder (Claude) | 1 Dec 2026 | Linux, Python 3.13.18, numpy 2.5.3, matplotlib 3.11.2 | working copy | 51 of 51 PASS · REPRODUCED |
| 1. Development folder (Claude) | 1 Dec 2026 | Notebook cells in an empty folder (embedded files, as in Colab without the repository) | working copy | 51 of 51 PASS · REPRODUCED; key figure byte-identical |
| 2. Clean copy of the **public** version (Claude) | 1 Dec 2026 | Fresh clone of github.com/Gabrielle-Guo/A3-for-ARCH7476 into an empty folder, `outputs/` deleted, README Option B only | commit c60aca0 | 51 of 51 PASS; 36 / 504 scenarios, 24 site combinations; REPRODUCED; wrote fig_site_windows.png, a4_windows_AF.dxf, a4_windows_AF.geojson, a4_site_results.csv |
| 2. Clean copy of the **public** version (Claude) | after the final push | same procedure | final commit | recorded in the package's Capsule page |
| 3. Independent environment (author) | 1 Dec 2026, 08:43 UTC | Google Colab, author's account, README Option A; Python 3.13.18, numpy 2.4.6, matplotlib 3.10.0 | public, commit bdf379d (code embedded in the notebook) | 51 of 51 PASS · REPRODUCED. Notebook saved with outputs: `runs/colab_run_2026-12-01_author.ipynb` |
| 3. Independent (peer) | 18 Dec 2026 | Di Zhang, peer's own machine, README only | public, commit 649e427 | ALL CHECKS PASS |
| 3. Independent (peer) | 20 Dec 2026 | Haoran Zhang (PhD student), peer's own machine, README only | public, commit ba878e2 | ALL CHECKS PASS |
| 3. Independent (peer) | 21 Dec 2026 | Ji Rui (PhD student), peer's own machine, README only | public, commit ba878e2 | ALL CHECKS PASS |

Code and inputs are unchanged since commit 649e427; later commits change documentation only (`git diff 649e427 HEAD -- a3src inputs reference run_all.py check_reproduction.py a3_seat_C.ipynb` is empty). The three peer reruns therefore ran the same code as the submitted version.

Earlier runs (26 Nov 2026, before the site step) gave 39 of 39 PASS in the same three settings of kind 1 and 2.

## Failure log

| # | What failed | Where | Repair | Status |
|---|---|---|---|---|
| F1 | A draft claimed an EPSG:2326 conversion and a verified 46.06 m OSM edge; no coordinates had been loaded | A3 draft | Claim withdrawn; OSM way ID kept as provenance only | Closed (A3) |
| F2 | "Skipped in the recorded run" and "runs in Colab" described the same check; a reader could not tell which run to trust | A3 report, slides 2, 3, 7, 8 | Replaced the GeoPandas check with the grid re-measurement, which needs no extra library; single entry point `run_all.py`; README states one expected RESULT line | Closed (A4) |
| F3 | First A4 run: check "offset rule not turned, north proxy: 0 of 3 at every window size" FAILED (observed 2 of 3 at 4.0 m, 1 of 3 at 4.5–5.5 m) | `a3src/a4_window_size.py` | The expectation was reasoned from the 6 m window only. In smaller windows the seat sits nearer the north edge and partly enters the north band. Recalculated two cases by hand (W = 6.0 m: 0 of 3; W = 5.0 m: 1 of 3) and replaced the check; the code was not changed | Closed; the Object Card limit row shows 0–2 of 3 |
| F4 | Key-figure title ran off the page | `a3src/figures.py` | Shortened | Closed |
| F6 | First attempt to draw the windows marked the whole garden as blocked (clear area 0 %) | `a3src/a4_site_windows.py` | The garden's own site boundary was being filled as a closed obstacle. Site boundaries excluded from obstacles; closed shapes larger than half the garden ignored | Closed |
| F8 | Merging the author's Colab-saved notebook into the updated notebook produced invalid JSON (commit dce760f, 3 Dec 2026) | `a3_seat_C.ipynb` | Notebook regenerated from the current code; the author's run kept separately in `runs/` | Closed |
| F7 | iB1000 arcs (polyline bulges) were first read as straight chords | `tools/extract_ib1000.py` | Bulges now read per vertex and sampled as arcs | Closed |
| F5 | The A3 report said S1 fails "if c₂ ≤ 1.30 m or c₁ ≥ 0.90 m" (w = 1.00 m). Rechecked: at exactly c₂ = 1.30 m or c₁ = 0.90 m, S1 scores 60 % and passes | A3 report, slide 6 | Corrected to "c₂ < 1.30 m or c₁ > 0.90 m" in the A4 Research Brief | Closed |

## What these checks do not establish

They show the code computes the stated geometry correctly and reproducibly. They do not show where people walk at Window C, how wide the movement corridor is, whether people stay at this seat, or whether c₁ = 0.30 m, c₂ = 1.50 m and s = 60 % are the right values.
