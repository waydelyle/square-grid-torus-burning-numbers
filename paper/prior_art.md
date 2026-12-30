# Prior Art, Benchmark Attribution, and Search Coverage Limits

Last updated: 30 December 2026

## Square-Grid Benchmark and Previously Determined Values

The primary open-interval benchmark is Pereira, de Rezende, Yunes, and Morato, [ESA 2024, Tables 4 and 5 and page 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol308-esa2024/LIPIcs.ESA.2024.94/LIPIcs.ESA.2024.94.pdf#page=14) (DOI `10.4230/LIPIcs.ESA.2024.94`; arXiv version `2404.17080v2`, 26 Sep 2024; Mendeley Data V2 `c95hp3m4mz`, 11 Nov 2024; REDU `10.25824/redu/zgx0h7`). ESA 2024 Tables 4 and 5 list exact values for `n = 3..42, 44..47, 50, 51` and leave 22 square-grid sides open: `43, 48, 49, 52..70`. Page 15 of ESA 2024 records monotonicity upper-bound inferences `20` for `n = 62` and `21` for `n = 66, 67` (raw Table 5 entries: `27, 28, 28`), and elementary ball volume lifts the raw Table 5 lower bound `11` to `20` for `n = 68, 69, 70`.

Three of those 22 ESA 2024 sides were already determined in published and preprint literature prior to this repository:

1. **Garcia-Diaz and Cornejo-Acosta**, *"A greedy heuristic for graph burning"*, [arXiv:2401.07577v2](https://arxiv.org/abs/2401.07577) (13 Jun 2024; v3 15 Sep 2024; published in *Computing* 107(3), Mar 2025, DOI [10.1007/s00607-025-01436-9](https://doi.org/10.1007/s00607-025-01436-9)), Table 4: solves `ILP-COV` to optimality via Gurobi for `b(G(50)) = 17`, `b(G(60)) = 19` (1,107 s), and `b(G(70)) = 21` (20,073 s), leaving `80 x 80` unresolved (`?`). (v1 of `2401.07577`, 15 Jan 2024, had `?` for both `60` and `70`; the exact optima enter in v2.)
2. **Cajica-Maceda, Chaurra-Gutierrez, Perez-Sansalvador, and Garcia-Diaz**, *"Graph burning: an overview of mathematical programs"*, [arXiv:2511.18292](https://arxiv.org/abs/2511.18292) (23 Nov 2025, Tables 4 and 6) and the journal version in *Mathematics* 14(6), 1011 (17 Mar 2026, DOI [10.3390/math14061011](https://doi.org/10.3390/math14061011), appendix): solve square grids of sides `50, 60, 70, 80, 90` via Gurobi 12.0.3 with row generation, obtaining `b(G(50)) = 17`, `b(G(60)) = 19`, `b(G(70)) = 21`, `b(G(80)) = 23`, and `b(G(90)) = 25`.
3. **Immediate corollary for `n = 61`:** Because clamping centers from `G(n+1)` into `G(n)` gives monotonicity `b(G(n)) <= b(G(n+1))`, `b(G(60)) = 19` combined with the ESA 2024 Table 5 upper bound `19` immediately fixes `b(G(61)) = 19`.

Recomputing the closure of ESA 2024 Table 5 under monotonicity, ball volume, and `{b(G(60)) = 19, b(G(70)) = 21}` leaves **19 open intervals** (`43, 48, 49, 52..59, 62..69`). All 19 are closed here. For `n = 60, 61, 70`, earlier determinations rest on floating-point MIP solver verdicts without published infeasibility certificates; our contribution for those three sides is strictly solver-independent integer-weight certification, not new exact values. In addition, because `b(G(80)) = 23` and `b(G(90)) = 25` are already published in `arXiv:2511.18292` and `10.3390/math14061011`, side `70` is not the computational frontier.

## Square Tori and MathWorld Formula Context

* **Asymptotic refutation of linear growth:** Mitsche, Pralat, and Roshanbin, *"Burning number of graph products"*, [arXiv:1505.03052](https://arxiv.org/abs/1505.03052) (12 May 2015; *Theoretical Computer Science* 746, 2018, DOI [10.1016/j.tcs.2018.06.036](https://doi.org/10.1016/j.tcs.2018.06.036)), Corollary 4.1, proved `b(C_m square C_n) = (1 + o(1))(3/2)^(1/3)(mn)^(1/3)` in the regime covering `m = n`. Blanc and Contat, *"Random burning of the Euclidean torus"*, [arXiv:2509.02562](https://arxiv.org/abs/2509.02562) (2 Sep 2025; *Random Structures & Algorithms*, Nov 2026, DOI [10.1002/rsa.70103](https://doi.org/10.1002/rsa.70103)) restates the deterministic square-torus asymptotic `(3/2)^(1/3) n^(2/3)`.
* **MathWorld display error:** [Wolfram MathWorld's Burning Number page](https://mathworld.wolfram.com/BurningNumber.html) (metadata dated 16 Dec 2026) displays `1 + ceil(n/2)` for `C_n square C_n`, corroborated as the Cartesian product of cycles by [Torus Grid Graph](https://mathworld.wolfram.com/TorusGridGraph.html). Since `G(n)` spans `T(n)`, `b(T(n)) <= b(G(n))`, so ESA 2024 grid values already refute `1 + ceil(n/2)` for `n = 13` and `n = 15..50` (37 of the 39 sides in `9..50` that beat the formula). Only `n = 11` and `n = 14` require a new torus witness to refute `1 + ceil(n/2)` independently of ESA grid values.
* **Torus table attribution:** Combining ball volume `(2k^3 + k)/3` with ESA 2024 grid upper bounds already fixes 6 exact torus values (`n = 10, 13, 16, 19, 26, 30`) and all 3 open intervals (`T(29) in [11, 12]`, `T(38) in [13, 14]`, `T(47) in [15, 16]`). No published table of exact square-torus burning numbers was found in our searches; the remaining 33 exact values (`n = 9, 11, 12, 14, 15, 17, 18, 20..25, 27, 28, 31..37, 39..46, 48..50`) are new within our search coverage.

## Lower-Bound Duality Precedent

The weighted covering inequality `w(U) <= sum_{r in R} max_{c in V} w(U intersect B(c, r))` is standard weak LP duality for set covering. For graph burning specifically, a continuous budgeted duality theorem of the same structure was recently proved for metric trees in *"Exact random covers of metric trees: balanced rounding, duality, and sharp thresholds"*, [arXiv:2608.18967](https://arxiv.org/abs/2608.18967) (19 Aug 2026). No prior publication was found that constructs explicit nonnegative integer grid-weight certificates paired with `D_4` first-ignition symmetry branching to certify exact burning numbers of square grids.

## Search Coverage and Priority Disclaimer

Live literature and repository checks were conducted through 30 December 2026 across:

* **Reached live:** ESA 2024 LIPIcs PDF, arXiv API and preprints (including recent graph-burning preprints through December 2026 such as `2606.10966` and `2608.18967`), Crossref API, DataCite, Semantic Scholar, Zenodo public API (7 targeted boolean queries for burning number / graph burning with grid, torus, square grid, 43, and 66; zero matching square-grid or square-torus closures), OEIS (all 11 `"burning number"` sequences inspected, including A263322, A368941, A368942, A369278, A369279, A390945, A395528, A401529, A402548, A003059, A001650; none is the square-grid or square-torus sequence), Wolfram MathWorld, GitHub public repositories and open PRs (including `NodesOnFire/GBP-MPs`, `nicectp/Dominance-and-symmetry-breaking-rules-for-the-Graph-Burning-Problem`, and `REDMAY1968/burning-number-narrow-fences`), HAL, MathOverflow API, and Math StackExchange question `5054864` (*"Burning number and optimal burning sequences"*, confirmed to be purely a conceptual question on the `d(x_i, x_j) >= j - i` definition from Bonato's 2021 survey with no grid or torus data).
* **Not reached or limited (explicit coverage gaps):**
  * **DBLP API** served an anti-bot verification page (HTTP 202) and was not queried programmatically.
  * **OpenAlex API** returned HTTP 429 (daily rate limit).
  * **Mendeley Data V2** (`c95hp3m4mz/2`, Nov 2024) exposed its public file index, but individual `.sol` download endpoints returned HTTP 403.
  * **Paywalled publisher PDFs** for *Theoretical Computer Science* (`10.1016/j.tcs.2018.06.036`) and *Computing* (`10.1007/s00607-025-01436-9`) were not opened directly; arXiv versions (`1505.03052` and `2401.07577v2/v3`) were consulted instead.
  * Unindexed manuscripts, theses, private repositories, or dynamic web portals not indexed by the above services could contain overlapping results.

Accordingly, claims of novelty ("19 new exact square-grid values" and "33 strictly new exact square-torus values") mean *not found within the search coverage documented above*, not an absolute guarantee of worldwide priority. No improvement is claimed for broadcast domination or multipacking.
