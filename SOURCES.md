# Data and source list

Status labels follow the Week 11 evidence trace: Supported as stated · Needs narrowing · Contradicted · Not yet established.

## 1. Site data

| Input | Source | Dates | Status |
|---|---|---|---|
| Garden boundary and mapped lines (paths, planters, structures, lift, elevated walkway) | Lands Department, HKSAR, iB1000 digital topographic map, sheet **T11-SW-10C**, DXF (open data, [DATA.GOV.HK](https://data.gov.hk/en-data/dataset/hk-landsd-openmap-development-hkms-digital-b1k)). Garden area extracted to `inputs/ib1000_garden_extract.json` with `tools/extract_ib1000.py` | Revision 2026-09-27; downloaded by the author 2026-12-01 | Site data (mapped, not surveyed) |
| Windows A–F (outlines) | **Drawn by the workflow, not by hand**: `a3src/a4_site_windows.py` applies one rule to the iB1000 extract (largest clear rectangle, ≥ 0.30 m from every mapped line and inside the garden, within a 14 m box centred on each A2 candidate point). Rule and code written with AI assistance (Claude, 1 Dec 2026); outlines checked by the author against the drawing and on site (18 Dec 2026): no change. Exported as `outputs/a4_windows_AF.dxf` / `.geojson` (EPSG:2326) | 2026-12-01 | Derived from site data; candidate points are the author's A2 choice |
| A2 candidate points A–F | Author's A2 map (Part 1), circle centres read as fractions of the garden extent (`inputs/config.json`) | A2, Oct 2026 | Design choice |
| Location | OpenStreetMap way 27059126, Harbour Road Garden (https://www.openstreetmap.org/way/27059126, © OpenStreetMap contributors, ODbL); used in A2/A3 for location only | — | Provenance |

Mapped iB1000 lines do not say which enclosed areas are planting and which are paving. Every closed mapped shape is therefore treated as not clear. The author checked the window outlines against the drawing and on site (18 Dec 2026): no change.

## 2. Assumptions used by the code

| Input | Where | Status |
|---|---|---|
| Seat 2.0 × 1.0 m, six placements S1–S6 (A3) | `inputs/config.json`, `inputs/variants.csv` | Design choice (Week 7 clinic: six alternatives) |
| Walking edge: east / north in A3; in A4 each window side in turn, with a **suggested** edge = the window side nearest the garden boundary | code + `outputs/a4_site_windows.csv` | Not yet established (map-based guess, not observed; Hillier 1993 supports the idea only) |
| Corridor half-width w = 0.75 / 1.00 / 1.50 m | `inputs/config.json` | Not yet established |
| c₁ = 0.30 m, c₂ = 1.50 m, s = 60 % (s = 70 % tested) | `inputs/config.json` | Not yet established; the sources below support a direction, not these distances |
| Window search box 14 m (A2 circle diameter); clearance 0.30 m from mapped lines (no source); 0.10 m raster | `inputs/config.json` | Working assumptions for drawing the windows; tested 10 / 14 / 18 m × 0.2 / 0.3 / 0.5 m (`outputs/a4_site_sensitivity.csv`) |

## 3. What "short stay" means here (two tiers)

1. **Constraint, tested by the geometry:** the seat does not overlap the assumed pedestrian corridor.
2. **Hypothesis, not tested:** a seat near the movement edge supports short stays. A **short stay** is the design intent: a person stopping at the seat for a while, rather than walking past. It is carried as a hypothesis from the sources below.

The **> 15 s stationary activity** (Mehta 2006) is not a definition of a short stay. It is the countable lower bound used to record stays in the next site observation.

## 4. Evidence trace

Week 11 evidence-trace check, one row per source that a key claim relies on. Locators for G, W and M were found with AI assistance and checked by the author against the sources on 1 Dec 2026. Anything not checked is labelled **Not yet established**.

| # | Citation · stable link | Retrieved | Locator | What it establishes, and under what conditions | How this project differs | Claim as used here (no broader than the source) | Status |
|---|---|---|---|---|---|---|---|
| G | Gehl, J. (2011) *Life Between Buildings: Using Public Space*, trans. J. Koch. Washington DC: Island Press. ISBN 978-1-59726-827-1. Book, no DOI | consulted 26 Nov 2026 | pp. 27 (Tivoli benches), 147–150 ("Zones for staying – the edge effect"), 155–159 ("Sitting") | Staying concentrates at the edges of spaces, where people can see activity; the most-used benches line the main path. Observational, mainly Scandinavian and European squares and streets | Hong Kong pocket garden, subtropical climate; one seat | A seat at an edge, in view of movement, is where staying is more likely. Gives no distances | Needs narrowing |
| W | Whyte, W. H. (1980) *The Social Life of Small Urban Spaces*. Washington DC: The Conservation Foundation. ISBN 0-89164-057-6. Book, no DOI | consulted 26 Nov 2026 | p. 28 ("Sitting Space"); pp. 20–21 (sitting in the main flow) | People sit most where there are places to sit; people also stop and sit in the main pedestrian flow. Time-lapse observation of New York plazas, 1970s | Garden edge, not a plaza; no counts at Window C | Providing a seat is the precondition. The corridor is a clearance rule for walkers, not a comfort claim | **Contradicted — target: the A3 assumption that comfort requires distance from the flow.** Not contradicted: staying near edges |
| M | Mehta, V. (2006) *Lively Streets: Exploring the Relationship Between Built Environment and Social Behavior*. PhD dissertation, University of Maryland. http://hdl.handle.net/1903/4165 | 1 Dec 2026 | p. 32, notes 1–3 (definition); Tables 18–19, p. 127 (seating); Table 22, p. 143 (correlations) | Stationary activity = standing, sitting or lying in one place outdoors > 15 s. Liveliness (stationary + social activity + duration) correlated with commercial seating (r = 0.78) and, more weakly, public seating (r = 0.34), n = 78 block-segments. Three commercial streets, Boston area | Public garden seat, not commercial seating; no businesses at the edge | Counting rule for the next observation; public seating is associated with more staying, weakly | Supported as stated (definition); Needs narrowing (seating) |
| M07 | Mehta, V. (2007) Lively streets: Determining environmental characteristics to support social behavior. *J. of Planning Education and Research* 27(2), 165–187. https://doi.org/10.1177/0739456X07307947 | 1 Dec 2026 | Full text not accessed | Journal version of M | — | Not used for any claim; findings are traced in M | Not yet established |
| MB | Mehta, V. & Bosson, J. K. (2010) Third places and the social life of streets. *Environment and Behavior* 42(6), 779–805. https://doi.org/10.1177/0013916509344677 | 1 Dec 2026 | Abstract only (results tables not accessed) | "Seating and shelter provisions are perhaps the most crucial" design characteristics for sociability on the Main Streets studied (businesses on two cities' and one town's Main Streets, Massachusetts) | Public garden, no businesses | Seating is among the design features linked to sociability on the studied Main Streets | Needs narrowing; detail Not yet established |
| H | Hillier, B., Penn, A., Hanson, J., Grajewski, T. & Xu, J. (1993) Natural movement: or, configuration and attraction in urban pedestrian movement. *Environment and Planning B* 20(1), 29–66. https://doi.org/10.1068/b200029 | 1 Dec 2026 | Abstract only (full text not accessed) | Pedestrian movement follows the configuration of the street grid; "integration" was consistently the most important measure. London areas | A garden interior; we did **not** apply space syntax: the suggested edge comes from a nearest-boundary rule | In principle, a walking edge can be chosen from the route network. It does not validate the north edge of Window C | Needs narrowing; edge Not yet established |

OpenAlex IDs: not recorded (the OpenAlex API was not reachable from the workspace). G and W are books (ISBN); M is a dissertation (handle); M07, MB and H have DOIs.

## 5. Figures

| Figure | Made by | Data |
|---|---|---|
| `outputs/fig_site_windows.png` (key figure, Object Card) | `a3src/figures.py: site_figure` | `inputs/ib1000_garden_extract.json`, `outputs/a4_site_results.csv` |
| `outputs/fig_window_size.png` | `a3src/figures.py: window_size_figure` | `outputs/a4_window_size_summary.csv`, `outputs/a4_offset_rule.csv` |
| `outputs/fig_window_plans.png` | `a3src/figures.py: window_plans_figure` | computed from `inputs/` |
| `outputs/fig_six_placements.png`, `fig_base_comparison_east.png`, `fig_base_comparison_north.png`, `fig_width_sensitivity.png` | `a3src/figures.py: a3_figures` | `outputs/a3_scenarios.csv`, `outputs/a3_width_sensitivity.csv` |

Re-running `python run_all.py` (or the Colab notebook) redraws every figure from these tables.
