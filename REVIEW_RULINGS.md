# Week 12 AI check: rulings

**Source:** AI-generated crit sheet, five critic personas (Method Referee, Rerunner, Client, Occupant Advocate, Design Panel), generated with Claude from pages 01–06 of the A4 PDF and run by the instructor, 2 Dec 2026. Not a grade.

**Labels** (Grounded / Off-target / Invented) are the author's: the room did not label these points, because the Week 12 session format was changed by the instructor. Arithmetic in the critique was rechecked against the code on 3 Dec 2026 (seat at 2.05 m passes for w = 0.65–1.55 m, c₂ ≥ 1.40 m, c₁ ≤ 0.45 m, s ≤ 70 %).

## Main pushbacks

| # | Criticism (summary) | Label | Ruling | What changed / why not |
|---|---|---|---|---|
| 1 | The robustness is built into the rule, not found in the site | Grounded | Adapt | Stated the closed form: lower bound 2.00 m = widest half-width 1.50 + half seat depth 0.50; upper bound 2.15 m = 0.75 + 1.50 − 0.60 + 0.50. The 504 size runs and the six mapped windows check fit (depth ≥ 2.65 m), not the seat's robustness (Brief p. 4, Object Card) |
| 2 | The flip tests cover S1, not the recommended 2.05 m seat | Grounded | Accept | Added flip limits for the 2.05 m seat and the 0.05 m margin at w = 1.50 m (pp. 2, 4, 6) |
| 3 | The seat is placed, not designed (facing, position along the edge, shade, legroom) | Grounded, partly outside the A4 decision | Adapt + Defer | Facing, legroom and shade listed as untested limits on the card and brief. The pavilion and seat design is deferred to the next design iteration: A4 decides placement only |
| 4 | The card's figure does not show the decision (clipped legend, undimensioned inset, unkeyed bands, "why C" missing) | Grounded | Adapt | Legend no longer clipped; inset dimensioned (2.05 m) and keyed; mapped structure labelled; "C is the A3 prototype, not a proven best of A–F" added to the card. A full redraw around Window C was not made |
| 5 | "Re-runnable" is not pinned: no URL, commit, versions, pass count | Off-target | Reject | These are on page 7 (Capsule), which the judge did not see. A one-line rerun note (repo, commit, 51/51 PASS) was still added to the card, because the card is read on its own |
| 5b | Window A's 14.0 m equals the 14 m search box, against "the site sets the maximum" | Grounded | Adapt | Wording changed: A's 14.0 m is the search-box limit; it does not affect the result because depth beyond 3.0 m has no effect |

## Individual critics

| Critic | Criticism | Label | Ruling |
|---|---|---|---|
| Method Referee | Which line is the set-out measured from? w is called both "width" and "half-width" | Grounded | Accept: distances are measured from the window side in `outputs/a4_windows_AF.dxf` (0.30 m inside the mapped line); "half-width w" used throughout |
| Method Referee | The card cites Gehl and Whyte as plain evidence | Grounded | Accept: "direction only, no distances" on the card |
| Rerunner | The rectangle search is not stated | Off-target (stated on p. 3) | Reject; the edge rule, lost in the clipped legend, is now on the figure |
| Client | Who signs off, and when? | Off-target (Route B: the author is the designer) | Adapt: the card names the two options, north edge as drawn or east edge with the seat turned 90° |
| Client | s is not defined on the card | Grounded | Accept |
| Occupant Advocate | The card's decision dropped "near the walking edge" | Grounded | Accept: both tiers restored in the decision box |
| Occupant Advocate | Count who stays: 15 s rule, time of day | Grounded | Adapt: "count stays > 15 s" added to the card's action |
| Occupant Advocate | The seat rectangle is not a body: legroom, wheelchair space | Grounded | Defer to design stage; listed as a limit |
| Design Panel | Provide a 1:50 plan and section | Off-target for the A4 scope | Defer: the next drawing after the site check |
| Design Panel | No site condition chose C | Grounded, already stated on p. 2 | Reject changing the window (choice made in A3); the sentence is now also on the card |

Ledger: one ruling (#2) is entered as row 11 with "AI check" as the source.
