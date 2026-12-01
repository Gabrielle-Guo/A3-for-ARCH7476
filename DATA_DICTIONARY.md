# Data dictionary

Units: metres (m), square metres (m²), percent (%). A3 and window-size test: local-metre schematic, x = distance inward from the east edge, y = distance south from the north edge. A4 site step: Hong Kong 1980 Grid (EPSG:2326) and the garden frame below.

## Inputs

Garden frame (A4 site step): origin at the garden's north-west corner, u along the north edge (4.74° from grid east), v towards the south.

### `inputs/config.json`

| Field | Value (default) | Meaning |
|---|---|---|
| `window_m` | 6.0 | Side of the square Window C used in A3 |
| `seat_long_m`, `seat_short_m` | 2.0, 1.0 | Seat footprint |
| `seat_centre_from_north_m` | 3.0 | Seat centre distance from the north edge (A3) |
| `widths_m` | 0.75, 1.0, 1.5 | Tested corridor half-widths w |
| `base_width_m` | 1.0 | w used for the base case |
| `c1_m`, `c2_m` | 0.30, 1.50 | Band starts at w + c₁ and ends at w + c₂ from the movement edge |
| `s_pct` | 60 | Minimum share of the seat inside the band to pass |
| `edge_proxies` | east, north | Edge treated as the movement edge |
| `sweep_step_m` | 0.05 | Step of the A3 position sweep |
| `window_sizes_m` | 4.0 … 7.0 (0.5 steps) | A4 window-size test |
| `window_rules` | proportional, fixed_offset | How the six placements follow the window size (see `a3src/a4_window_size.py`) |
| `offset_rule_centres_m` | 2.00, 2.05, 2.10, 2.15 | Seat-centre distances tested for the offset rule |
| `site_extract` | inputs/ib1000_garden_extract.json | Garden area of LandsD iB1000 sheet T11-SW-10C (EPSG:2326, m) |
| `cell_m` | 0.10 | Raster cell for the clear-area map |
| `clearance_m` | 0.30 | Minimum distance from any mapped line for an area to count as clear |
| `zone_m` | 14.0 | Each window is searched inside a box this size, centred on its A2 candidate point (the A2 circle diameter) |
| `window_anchors_uv_m` | A–F | A2 candidate points in the garden frame (u east along the north edge, v south), metres |
| `s_test_pct` | 70 | Stricter share tested alongside s |
| `sens_zone_m`, `sens_clearance_m` | 10, 14, 18 · 0.2, 0.3, 0.5 | Search-box sizes and clearances re-run for the sensitivity table |
| `setout_centre_m` | 2.05 | Nominal (provisional) seat-centre distance used for the set-out drawings: passes at s = 60 % and 70 %, and leaves 0.05 m to the widest corridor |

### `inputs/variants.csv`

| Column | Meaning |
|---|---|
| `variant` | S1–S6 |
| `position` | Near / Centre / Far |
| `orientation` | parallel (long side N–S, along the east edge) / perpendicular (long side E–W) |
| `long_axis` | N-S or E-W |
| `centre_from_east_m` | Seat centre distance from the east edge in the 6 × 6 m window: 2.2 / 3.2 / 4.3 |

## Outputs

| File | Rows | Columns |
|---|---|---|
| `a3_scenarios.csv` | 36 | variant, position, orientation, edge_proxy, w_m, corridor_overlap_m2 (seat area inside the corridor 0–w), band_share_pct (% of seat area inside the band w+c₁ to w+c₂), seat_area_m2, inside_window, geometry (clear / conflict), passes_rule |
| `a3_variant_summary.csv` | 6 | per variant and edge: min / max band share, max overlap, passes all widths; passes_all_36_conditions |
| `a3_position_sweep.csv` | 61 | parallel seat, east edge, centre 1.50–4.50 m in 0.05 m steps: share_min_pct, max_overlap_m2, passes_all_widths |
| `a3_width_sensitivity.csv` | 322 | S1 and S2, east edge, w from 0.50 to 2.10 m in 0.01 m steps |
| `a4_window_size.csv` | 504 | rule, window_m, variant, orientation, centre_from_east_m, centre_from_north_m, edge_proxy, w_m, fits_window, corridor_overlap_m2, band_share_pct (blank if the seat does not fit), passes_rule |
| `a4_window_size_summary.csv` | 84 | rule, window_m, variant, fits_window, east_base_share_pct, east_widths_passed_of_3, all_conditions_passed_of_6 |
| `a4_offset_rule.csv` | 84 | case (east / north_turned / north_unturned), window_m, centre_from_edge_m, edge_proxy, fits_window, share_min_pct, max_overlap_m2, widths_passed_of_3 |
| `a4_site_windows.csv` | 6 | window, size_u_m (along the north edge), size_v_m, u0/u1/v0/v1 (garden frame), suggested_edge, side_to_boundary_m, corners_hk1980 |
| `a4_site_results.csv` | 24 | window, walking_edge, suggested_edge, depth_m, length_m, seat_fits, pass_centres_s60, pass_centres_s70, passes_s60, passes_s70 |
| `a4_windows_AF.dxf`, `a4_windows_AF.geojson` | 6 + 6 | Window outlines and seat set-out rectangles (centre 2.05 m from the suggested edge), EPSG:2326; open in AutoCAD / QGIS over the iB1000 tile |
| `a4_site_sensitivity.csv` | 54 | zone_m, clearance_m, window, size_u_m, size_v_m, sides_pass_s60_of_4, suggested_edge |
| `a3_checks.csv` | 51 | n, check, expected (set before running), observed, status |
| `run_record.txt` | – | date, environment, results, RESULT line |
| `versions.txt` | – | python, numpy, matplotlib, platform of the run that wrote `outputs/` |

## Rule (set in A3, before any run)

A scenario passes if `corridor_overlap_m2 = 0` **and** `band_share_pct ≥ s`. A seat that does not fit inside the window is reported as "does not fit" and does not pass.
