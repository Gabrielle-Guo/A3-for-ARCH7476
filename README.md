# Window C seat placement — reproducibility capsule (ARCH7476 A3 → A4)

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Gabrielle-Guo/A3-for-ARCH7476/blob/main/a3_seat_C.ipynb)

ARCH7476 Evidence-Based Generative Design · Guo Xinghe · Route B (live studio application).

**Decision:** where to place one 2.0 × 1.0 m pavilion seat in Harbour Road Garden (Wan Chai), starting with Window C, so that the walking corridor stays clear (the constraint this workflow proves) and the seat sits near the movement edge (a short-stay hypothesis, see `SOURCES.md`).

**Key figure:** `outputs/fig_site_windows.png`. Re-running the workflow redraws the six windows from the iB1000 extract and the figure from `outputs/a4_site_results.csv`; a correct re-run ends with `RESULT: ALL CHECKS PASS · REPRODUCED`.

## Run it (about one minute)

**Option A: Google Colab, nothing to install**

1. Click the **Open in Colab** badge above.
2. Sign in with any Google account.
3. Choose **Runtime → Run all**. If Colab warns that the notebook was not written by Google, choose **Run anyway**.
4. Section 3 prints the run record. The last line must read `RESULT: ALL CHECKS PASS · REPRODUCED`.
5. Section 4 shows the key figure.

The notebook needs nothing uploaded: it carries the code, the inputs and the small iB1000 extract.

**Option B: your own computer (Python 3.10 or newer)**

```bash
git clone https://github.com/Gabrielle-Guo/A3-for-ARCH7476.git
cd A3-for-ARCH7476
pip install -r requirements.txt
python run_all.py
```

The last line printed must read `RESULT: ALL CHECKS PASS · REPRODUCED`; the key figure is written to `outputs/fig_site_windows.png`. Exit code 0 means every check passed.

Both options run the same file (`run_all.py`) and the same 51 checks, and write the same files, including `outputs/fig_site_windows.png`, `outputs/a4_windows_AF.dxf`, `outputs/a4_windows_AF.geojson` and `outputs/a4_site_results.csv`. No step is optional or skipped, and no GIS library is needed.

## What the workflow does

| Step | Detail |
|---|---|
| Input | `inputs/config.json` (seat, w, c₁, c₂, s, window rule) and `inputs/variants.csv` (S1–S6), which are assumptions; `inputs/ib1000_garden_extract.json`, the garden area of LandsD iB1000 sheet T11-SW-10C (site data). See `SOURCES.md` |
| A3 baseline | Six alternative placements of one seat × three corridor half-widths × two edge proxies = 36 scenarios; position sweep; width sensitivity |
| A4 window-size test | The 36 scenarios repeated for square windows of 4.0–7.0 m, with the six placements either scaled with the window (proportional) or kept at their distances in metres (fixed offset) = 504 scenarios; plus the offset rule (parallel seat, centre 2.00–2.15 m from the movement edge) at every size |
| A4 site windows | Windows A–F drawn from the iB1000 extract by one rule: the largest clear rectangle (≥ 0.30 m from every mapped line, inside the garden) within 14 m of each A2 candidate point. The seat is then tested in each window with each of its four sides as the walking edge: 24 window × edge combinations, each a seat-position sweep × 3 widths × 2 values of s (60 %, 70 %). The drawing rule is re-run for search boxes of 10 / 14 / 18 m and clearances of 0.2 / 0.3 / 0.5 m |
| Rule (set in A3, before running) | Pass if the seat has 0 m² inside the corridor (0 to w from the edge) **and** at least s = 60 % of its area inside the band (w + c₁ to w + c₂) |
| Checks | 25 A3 internal geometry checks; a grid cross-check that re-measures all 36 scenarios on a 1 cm grid; 13 A4 window-size checks; 12 A4 site checks (incl. a raster-free clearance check of every window); comparison of four result tables with `reference/` (tolerance 0.01) |
| Output | CSV tables, seven figures, window outlines as `outputs/a4_windows_AF.dxf` and `.geojson` (EPSG:2326), `outputs/a3_checks.csv`, `outputs/run_record.txt`, `outputs/versions.txt` |

## Files

| File | Role |
|---|---|
| `run_all.py` | Runs everything and prints the run record |
| `a3src/a3_workflow.py` | Geometry, rule, A3 scenarios, sweep, 25 internal geometry checks, grid cross-check |
| `a3src/a4_window_size.py` | A4 window-size test, offset rule, 13 checks |
| `a3src/a4_site_windows.py` | A4 site step: garden frame, clear area, windows A–F, seat test per side, 12 checks, DXF/GeoJSON export |
| `tools/extract_ib1000.py`, `tools/dxfread.py` | Made `inputs/ib1000_garden_extract.json` from the iB1000 DXF tile (run once; the tile itself is not in the repository) |
| `a3src/figures.py` | All figures, drawn from the computed tables |
| `check_reproduction.py`, `reference/` | Compares a fresh run with the reference tables |
| `a3_seat_C.ipynb` | Colab notebook; carries its own copy of the files above |
| `inputs/` | Every assumption, in one place |
| `outputs/` | Tables, figures, check log, run record of the last run |
| `DATA_DICTIONARY.md` | Every input field and output column, with units |
| `SOURCES.md` | Inputs, literature with page locators, figure sources |
| `VERIFICATION.md` | Checks, reruns and failure log |
| `AI_PROMPT_LOG.md` | What AI was asked to do and how each output was checked |
| `REVIEW_RULINGS.md` | Week 12 AI-check critique: label and ruling for each point |
| `runs/colab_run_2026-12-01_author.ipynb` | The author's Colab run, saved with its outputs (51 of 51 PASS) |
| `requirements.txt` | numpy, matplotlib |

The GitHub repository also holds `Window_C_Peer_Run.ipynb` and `Window_C_Peer_Run (1).ipynb`, the author's separate peer-review notebooks. They are not part of this capsule's run or checks and are left out of the ZIP.

## Environment of the recorded run

Python 3.13.18 · numpy 2.5.3 · matplotlib 3.11.2 · Linux x86_64, 1 Dec 2026 (`outputs/versions.txt`). Colab prints its own versions in section 1. Results are compared with a tolerance of 0.01, so other recent versions reproduce the same tables.

## Rerun record

Full table with versions: `VERIFICATION.md`, "Recorded runs".

| Who | Date | Where | Result |
|---|---|---|---|
| Author | 1 Dec 2026 | Google Colab (Option A) | 51 of 51 PASS · REPRODUCED |
| Di Zhang (peer) | 18 Dec 2026 | Own machine (README only) | ALL CHECKS PASS |
| Haoran Zhang (peer, PhD student) | 20 Dec 2026 | Own machine (README only) | ALL CHECKS PASS |
| Ji Rui (peer, PhD student) | 21 Dec 2026 | Own machine (README only) | ALL CHECKS PASS |

Code and inputs have not changed since commit 649e427, so the three peer reruns used the same code as the submitted version. The author's Colab run used commit bdf379d, which differs only in `a3src/figures.py` (figure labels and layout); the checks and tables are the same.

## Results under the default assumptions

- A3, 6 × 6 m, east edge, w = 1.00 m: S1 80 %, S2 60 %, S4 15 %, S3/S5/S6 0 %. No placement passes all 36 conditions.
- A3 sweep: a parallel seat whose centre is 2.00–2.15 m from the east edge passes all three widths.
- A4, 5 × 5 m with the geometry kept (proportional): S1 moves to 1.83 m from the edge and overlaps the w = 1.50 m corridor by 0.33 m², so it passes 2 of 3 widths. Across 4.0–7.0 m the label that passes changes (S3 at 4.0 m, S1 at 5.5 m, none at 4.5, 5.0, 6.0, 6.5 or 7.0 m).
- A4, fixed offsets: results are those of A3 wherever the seat fits; S4–S6 do not fit the smaller windows.
- A4, offset rule: a parallel seat with its centre 2.00–2.15 m from the movement edge passes all three widths at every window size from 4.0 to 7.0 m. If movement runs along the north edge, the same seat (not turned) passes 0–2 of 3.
- A4, size limits: the workflow needs a window at least 2.65 m deep from the walking edge (2.50 m passes only at 2.00 m, with no margin) and 2.0 m long along it. It sets no maximum: the band ends 3.0 m from the edge, so the maximum is the site's.
- A4, site windows from iB1000: A 6.8 × 14.0 m, B 11.6 × 6.5 m, C 6.2 × 5.4 m (A3 assumed 6.0 × 6.0 m), D 12.0 × 6.4 m, E 7.6 × 10.1 m, F 6.9 × 9.4 m. All 24 window × walking-edge cases pass: 2.00–2.15 m at s = 60 %, 2.00–2.05 m at s = 70 %. The set-out drawings use a nominal 2.05 m, which passes at both values of s and leaves 0.05 m to the widest corridor; it is provisional until the walking edge is observed.
- A4, drawing-rule sensitivity: with search boxes of 10–18 m and clearances of 0.2–0.5 m, window sizes change (Window C from 4.1 × 4.3 m to 6.3 × 5.6 m) but all six windows keep passing on all four sides. The suggested edge changes for A (north / west) and D (south / east), not for C (north). Suggested walking edge (window side nearest the garden boundary): north for A, B, C; south for D, E, F.

## Change an assumption

Edit `inputs/config.json` or `inputs/variants.csv` and run again. The internal checks and the reference comparison describe the default inputs, so they will then report differences; that is expected and shows what changed.

## Limits

The A3 and window-size tests use schematic geometry in local metres. The site step uses LandsD iB1000 map lines; it cannot tell planting from paving, so every closed mapped shape is treated as not clear; the author checked the window outlines against the drawing and on site (18 Dec 2026): no change. The walking edge (suggested from the map, not observed), w, c₁, c₂ and s are assumptions. The sources in `SOURCES.md` support placing a seat at the edge and in view of movement; they do not give these distances. Nothing here measures pedestrian flow, short stays or comfort.

## AI-assisted disclosure

AI (ChatGPT, 13 Nov 2026; Claude, 15 Nov – 3 Dec 2026) was used mainly for Python coding (workflow, checks, figures, notebook and the window-drawing rule), for setting up this GitHub repository and the Colab notebook, for the clean-copy reruns (run kinds 1 and 2 in `VERIFICATION.md`), and for some changes to the documents and package pages. The author downloaded and supplied the site data (LandsD iB1000 DXF), checked the window outlines on site, checked every source locator, and made the design decisions: Window C, the assumptions and thresholds, and the placement judgement. Full record of every prompt and check: `AI_PROMPT_LOG.md`.

Base map: Lands Department, HKSAR, iB1000 (open data via DATA.GOV.HK). Location reference © OpenStreetMap contributors (ODbL).
