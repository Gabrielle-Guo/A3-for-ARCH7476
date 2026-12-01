# Data and source list

Status labels follow the Week 11 evidence trace: Supported as stated · Needs narrowing · Contradicted · Not yet established.

## 1. Site data

| Input | Source | Dates | Status |
|---|---|---|---|
| Garden boundary and mapped lines (paths, planters, structures, lift, elevated walkway) | Lands Department, HKSAR, iB1000 digital topographic map, sheet **T11-SW-10C**, DXF (open data, [DATA.GOV.HK](https://data.gov.hk/en-data/dataset/hk-landsd-openmap-development-hkms-digital-b1k)). Garden area extracted to `inputs/ib1000_garden_extract.json` with `tools/extract_ib1000.py` | Revision 2026-09-27; downloaded by the author 2026-12-01 | Site data (mapped, not surveyed) |
| Windows A–F (outlines) | **Drawn by the workflow, not by hand**: `a3src/a4_site_windows.py` applies one rule to the iB1000 extract (largest clear rectangle, ≥ 0.30 m from every mapped line and inside the garden, within a 14 m box centred on each A2 candidate point). Rule and code written with AI assistance (Claude, 1 Dec 2026); outlines to be checked by the author against the drawing and on site. Exported as `outputs/a4_windows_AF.dxf` / `.geojson` (EPSG:2326) | 2026-12-01 | Derived from site data; candidate points are the author's A2 choice |
| A2 candidate points A–F | Author's A2 map (Part 1), circle centres read as fractions of the garden extent (`inputs/config.json`) | A2, Oct 2026 | Design choice |
| Location | OpenStreetMap way 27059126, Harbour Road Garden (https://www.openstreetmap.org/way/27059126, © OpenStreetMap contributors, ODbL); used in A2/A3 for location only | — | Provenance |

Mapped iB1000 lines do not say which enclosed areas are planting and which are paving. Every closed mapped shape is therefore treated as not clear. The window outlines should be checked on site.

## 2. Assumptions used by the code

| Input | Where | Status |
|---|---|---|
| Seat 2.0 × 1.0 m, six placements S1–S6 (A3) | `inputs/config.json`, `inputs/variants.csv` | Design choice (Week 7 clinic: six alternatives) |
| Walking edge: east / north in A3; in A4 each window side in turn, with a **suggested** edge = the window side nearest the garden boundary | code + `outputs/a4_site_windows.csv` | Not yet established (suggested from the map, not observed) |
| Corridor half-width w = 0.75 / 1.00 / 1.50 m | `inputs/config.json` | Not yet established |
| c₁ = 0.30 m, c₂ = 1.50 m, s = 60 % (s = 70 % tested) | `inputs/config.json` | Not yet established; the sources below support a direction, not these distances |
| Clearance 0.30 m from mapped lines; 0.10 m raster | `inputs/config.json` | Working assumption for drawing the windows |

## 3. What "short stay" means here (two tiers)

1. **Constraint, tested by the geometry:** the seat keeps the walking corridor clear (an accessible seat location). This is what the workflow establishes.
2. **Hypothesis, not tested:** a seat near the movement edge supports short stays. In this project a **short stay** is the design intent: a person stopping at the seat for a while, rather than walking past. It is carried as a hypothesis from the sources below.

The **> 15 s stationary activity** (Mehta 2006) is not a definition of a short stay. It is the countable lower bound used to record stays in the next site observation.

## 4. Literature

Page locators were found with AI assistance (see `AI_PROMPT_LOG.md`) and checked by the author against the sources on 1 Dec 2026.

| # | Source | Locator | What it establishes, and under what conditions | Claim as used here | Status |
|---|---|---|---|---|---|
| G | Gehl, J. (2011) *Life Between Buildings: Using Public Space*, trans. J. Koch. Washington DC: Island Press. ISBN 978-1-59726-827-1 (book, no DOI) | pp. 9–12, 27, 147–150, 155–159 | Staying concentrates at the edges of spaces, with a view of activity; most-used benches line the main path (p. 27). Mainly European squares and streets | A seat at an edge, in view of movement, is where staying is most likely | Needs narrowing: direction only, no distances |
| W | Whyte, W. H. (1980) *The Social Life of Small Urban Spaces*. Washington DC: The Conservation Foundation. ISBN 0-89164-057-6 (book, no DOI) | pp. 19–21, 28 | People sit most where there are places to sit (p. 28); people stop and sit in the main flow (pp. 20–21). New York plazas, 1970s | Providing the seat is the precondition; the corridor is a clearance rule for walkers, not a comfort claim | Contradicted (the A3 reading that comfort needs distance from the flow) |
| M | Mehta, V. (2006) *Lively Streets: Exploring the Relationship Between Built Environment and Social Behavior*. PhD dissertation, University of Maryland. http://hdl.handle.net/1903/4165 | p. 32, notes 1–3 | Stationary activity = standing, sitting or lying in one place outdoors for > 15 s. Boston-area commercial streets | Counting rule for the next observation | Supported as stated (as a definition) |
| M07 | Mehta, V. (2007) Lively streets: Determining environmental characteristics to support social behavior. *Journal of Planning Education and Research* 27(2), 165–187. https://doi.org/10.1177/0739456X07307947 | article | Stationary and social activities on streets are associated with seating and other street-edge features. Neighbourhood commercial streets | Seat + edge as conditions for staying | Needs narrowing: streets, not a garden; no distances |
| MB | Mehta, V. & Bosson, J. K. (2010) Third places and the social life of streets. *Environment and Behavior* 42(6), 779–805. https://doi.org/10.1177/0013916509344677 | article | Seating and shelter are perhaps the most important design features for sociability on Main Streets. Three Massachusetts towns and cities | Providing seating matters more than its exact position | Needs narrowing: business frontages, not a garden |
| H | Hillier, B., Penn, A., Hanson, J., Grajewski, T. & Xu, J. (1993) Natural movement: or, configuration and attraction in urban pedestrian movement. *Environment and Planning B* 20(1), 29–66. https://doi.org/10.1068/b200029 | article | Pedestrian movement follows the configuration of the route network; integration is the strongest predictor. London areas | Supports choosing the walking edge from mapped routes (the method); it does not say which side of a window that is | Needs narrowing: predicts potential movement, not counted flow |

OpenAlex IDs: not recorded. G and W are books without DOIs (ISBNs given); M is a dissertation (handle given). M07, MB and H are identified by DOI.

## 5. Figures

| Figure | Made by | Data |
|---|---|---|
| `outputs/fig_site_windows.png` (key figure, Object Card) | `a3src/figures.py: site_figure` | `inputs/ib1000_garden_extract.json`, `outputs/a4_site_results.csv` |
| `outputs/fig_window_size.png` | `a3src/figures.py: window_size_figure` | `outputs/a4_window_size_summary.csv`, `outputs/a4_offset_rule.csv` |
| `outputs/fig_window_plans.png` | `a3src/figures.py: window_plans_figure` | computed from `inputs/` |
| `outputs/fig_six_placements.png`, `fig_base_comparison_east.png`, `fig_base_comparison_north.png`, `fig_width_sensitivity.png` | `a3src/figures.py: a3_figures` | `outputs/a3_scenarios.csv`, `outputs/a3_width_sensitivity.csv` |

Re-running `python run_all.py` (or the Colab notebook) redraws every figure from these tables.
