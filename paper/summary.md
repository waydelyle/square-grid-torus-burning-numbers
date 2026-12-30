# Exact Burning Numbers and Integer-Weight Certificates for Square Grids and Square Tori

30 December 2026 | Wayde Lyle

This repository establishes **19 new exact square-grid burning numbers** (`43:16; 48-49:17; 52-56:18; 57-59:19; 62-66:20; 67-69:21`), supplies **solver-independent integer-weight certificates for 3 previously determined square-grid values (`n = 60, 61, 70`)**, and establishes **33 strictly new exact square-torus burning numbers** across `T(9)` through `T(50)` (alongside 6 exact torus values and 3 open intervals implied by ball volume plus ESA 2024 grid bounds). Every upper bound is backed by a legal ordered burning sequence, and every lower bound is backed either by an explicit nonnegative integer-weight certificate, elementary ball volume, or a finite exhaustive proof replayed by two independent programs. Worldwide priority remains subject to the search coverage limits documented in [prior_art.md](prior_art.md).

## Square Grids `G(n) = P_n square P_n`

Write `G(n)` for the Cartesian product of two `n`-vertex paths. The baseline benchmark is Pereira, de Rezende, Yunes, and Morato, [ESA 2024, Table 5 and page 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol308-esa2024/LIPIcs.ESA.2024.94/LIPIcs.ESA.2024.94.pdf#page=14), which left 22 grid sides (`43, 48, 49, 52..70`) unresolved. On page 15, the ESA 2024 authors infer monotonicity upper bounds of `20` for side `62` and `21` for sides `66` and `67` (improving raw Table 5 entries `27`, `28`, and `28`), while for sides `68` through `70` the printed lower bound `11` strengthens to `20` by elementary ball volume.

Three of those 22 ESA intervals were previously determined in the literature before this work:
- `b(G(60)) = 19` and `b(G(70)) = 21` were solved to optimality using Gurobi with `ILP-COV` by Garcia-Diaz and Cornejo-Acosta ([arXiv:2401.07577v2](https://arxiv.org/abs/2401.07577), 13 Jun 2024, Table 4; *Computing* 107(3), Mar 2025, [10.1007/s00607-025-01436-9](https://doi.org/10.1007/s00607-025-01436-9)), and independently reproduced by Cajica-Maceda, Chaurra-Gutierrez, Perez-Sansalvador, and Garcia-Diaz ([arXiv:2511.18292](https://arxiv.org/abs/2511.18292), 23 Nov 2025, Tables 4 and 6; *Mathematics* 14(6), 1011, 17 Mar 2026, [10.3390/math14061011](https://doi.org/10.3390/math14061011)).
- `b(G(61)) = 19` follows immediately from `b(G(60)) = 19`, grid monotonicity `b(G(n)) <= b(G(n+1))`, and the ESA 2024 Table 5 upper bound `19`.
- Furthermore, Cajica-Maceda et al. ([arXiv:2511.18292](https://arxiv.org/abs/2511.18292); [10.3390/math14061011](https://doi.org/10.3390/math14061011)) also report `b(G(80)) = 23` and `b(G(90)) = 25` via Gurobi 12.0.3 with row generation, so `n = 70` is not the computational frontier for square grids.

Because the prior determinations for `n = 60` and `n = 70` rely on floating-point MIP solver verdicts with no published infeasibility certificates, we include explicit solver-independent integer-weight certificates and witnesses for `n = 60, 61, 70` alongside the 19 newly determined exact values:

| Side `n` | ESA 2024 interval (with p. 15 & volume) | Prior published status | Exact `b(G(n))` | Lower-bound certificate |
|---|---|---|---|---|
| 43 | `[15, 16]` | Open | **16** (new) | `D_4` branch (`253` orbits, `seed43 + branch43`) |
| 48, 49 | `[16, 17]` | Open | **17** (new) | Single matrix (`dual48`, `band49`) |
| 52 | `[17, 18]` | Open | **18** (new) | `D_4` branch (`351` orbits, `seed52 + branch52`) |
| 53 through 56 | `[17, 18]` | Open | **18** (new) | Single matrix (`band53..band56`) |
| 57 | `[18, 19]` | Open | **19** (new) | `D_4` branch (`435` orbits, `seed57 + branch57`) |
| 58, 59 | `[18, 19]` | Open | **19** (new) | Single matrix (`band58`, `band59`) |
| 60 | `[18, 19]` | Previously determined (`19`, Gurobi; `2401.07577v2`, `2511.18292`, `10.3390/math14061011`) | 19 (certified here) | Single matrix (`band60`) |
| 61 | `[18, 19]` | Previously determined (`19`, from `b(G(60))=19` + monotonicity + ESA UB `19`) | 19 (certified here) | Single matrix (`band61`) |
| 62 | `[18, 20]` (raw UB `27`) | Open | **20** (new) | `D_4` branch (`496` orbits, `seed62 + branch62`) |
| 63 through 65 | `[19, 20]` | Open | **20** (new) | Single matrix (`band63..band65`) |
| 66 | `[19, 21]` (raw UB `28`) | Open | **20** (new) | Single matrix (`band66`) |
| 67 | `[19, 21]` (raw UB `28`) | Open | **21** (new) | `D_4` branch (`595` orbits, `seed67 + branch67`) |
| 68, 69 | `[20, 21]` (raw LB `11`) | Open | **21** (new) | Single matrix (`dual68`, `band69`) |
| 70 | `[20, 21]` (raw LB `11`) | Previously determined (`21`, Gurobi; `2401.07577v2`, `2511.18292`, `10.3390/math14061011`) | 21 (certified here) | Single matrix (`band70`) |

The transition between sides `66` and `67` illustrates both regimes. The [20-round witness](../witnesses/G66_20.txt) burns all 4,356 vertices of `G(66)`, while for 19 rounds the [integer grid weights](../certificates/band66.txt) sum to `4,356,000,044` against a maximum 19-ball sum of `3,999,244,647` (a positive gap of `356,755,397`). At side `67`, every canonical first-ignition orbit fails at 20 rounds (`595/595` orbits certified with minimum gap `2,770`), and the [21-round sequence](../witnesses/G67_21.txt) burns all 4,489 vertices.

![First arrival times on G(66) and square-grid burning numbers](../figures/diagnostic.png)

## Weak LP Duality and Integer Certification

The graph is simple and undirected, with horizontal and vertical neighbors (wrapping only on tori). Following [Bonato, Janssen, and Roshanbin](https://doi.org/10.1080/15427951.2015.1103339) and [ESA 2024](https://doi.org/10.4230/LIPIcs.ESA.2024.94), ignition `i` is selected from vertices unburned at the end of round `i - 1`, and previously lit vertices spread simultaneously. Thus sources `i < j` must satisfy `d(s_i, s_j) >= j - i` (equality is legal), and at the end of `k` rounds the closed balls `B(s_i, k - i)` must cover `V`.

For lower bounds, we relax ignition legality and ask whether any centers `{c_r}_{r in R}` cover a target region `U subseteq V` using radii `R subseteq {0, ..., k - 1}`. By standard weak LP duality for set covering, for any nonnegative integer vertex weights `w: U -> Z_{>= 0}`, every feasible cover satisfies:

    sum_{v in U} w(v) <= sum_{r in R} max_{c in V} sum_{v in U intersect B(c, r)} w(v).

A strict reverse inequality (`gap > 0`) is a direct integer infeasibility certificate requiring no floating-point MIP verdict and no SAT UNSAT trace. A continuous budgeted duality criterion of the same form was recently established for graph burning on metric trees ([arXiv:2608.18967](https://arxiv.org/abs/2608.18967), Aug 2026). The methodological contribution of this work is limited to constructing explicit nonnegative integer weight matrices for two-dimensional square grids and combining them with lossless `D_4` first-ignition symmetry branching for the five threshold sides where a single global matrix does not suffice.

For 17 sides (`48, 49, 53..56, 58..61, 63..66, 68..70`), a single integer weight matrix suffices (`U = V`, `R = {0, ..., k - 1}`). For the five threshold sides (`43, 52, 57, 62, 67`), we fix the center `p` of the largest ball `B(p, k - 1)`. The 8 automorphisms of `D_4` reduce all `n^2` first positions losslessly to the canonical triangle `0 <= x <= y <= floor((n - 1)/2)`, setting `U = V \ B(p, k - 1)` and `R = {0, ..., k - 2}` with no symmetry assumed on remaining centers or residual weights. The standalone C++20 verifier [check_grid.cpp](../verifier/check_grid.cpp) scans clipped row intervals in original coordinates over all `c in V` (including centers inside `B(p, k - 1)`), checks every entry lies in `[0, 10^9]` (preventing 64-bit overflow since `n <= 100`, `k <= 32`), and confirms full canonical orbit coverage:

| Side `n` | Excluded `k` | Canonical `D_4` first positions | Smallest positive integer gap |
|---|---|---|---|
| 43 | 15 | 253 | 7,605 |
| 52 | 17 | 351 | 4,507 |
| 57 | 18 | 435 | 2,628 |
| 62 | 19 | 496 | 40,993 |
| 67 | 20 | 595 | 2,770 |
| **Total** | | **2,130** | **All positive** |

## Square Tori `T(n) = C_n square C_n` and MathWorld Formula Correction

For the square torus `T(n) = C_n square C_n`, [Wolfram MathWorld's Burning Number table](https://mathworld.wolfram.com/BurningNumber.html) displays `1 + ceil(n/2)`. That linear formula was already refuted asymptotically by Mitsche, Pralat, and Roshanbin ([arXiv:1505.03052](https://arxiv.org/abs/1505.03052), Corollary 4.1, 2015), who proved `b(C_m square C_n) = (1 + o(1))(3/2)^(1/3)(mn)^(1/3)` in the range covering `m = n`, and restated for the square torus as `(3/2)^(1/3) n^(2/3)` by Blanc and Contat ([arXiv:2509.02562](https://arxiv.org/abs/2509.02562), Sep 2025; *Random Structures & Algorithms*, [10.1002/rsa.70103](https://doi.org/10.1002/rsa.70103), Nov 2026). Moreover, because `G(n)` is a spanning subgraph of `T(n)`, `b(T(n)) <= b(G(n))` holds for all `n`, so ESA 2024 grid values already lie strictly below `1 + ceil(n/2)` for `n = 13` and `n = 15..50`.

We treat the MathWorld discrepancy strictly as a concrete formula correction and provide explicit torus witnesses across `n = 9..50`. Only `n = 11` (`b(T(11)) = 6 < 7`, e.g., `(0,0), (6,7), (5,3), (10,4), (2,5), (1,6)`) and `n = 14` (`b(T(14)) = 7 < 8`) require a new torus witness to refute `1 + ceil(n/2)` independently of ESA 2024 grid values.

A radius-`r` ball on `T(n)` has at most `2r^2 + 2r + 1` vertices, so `k` rounds cover at most `(2k^3 + k)/3` vertices. Combining this volume lower bound with ESA 2024 grid upper bounds already determines **6 exact torus values** (`n = 10, 13, 16, 19, 26, 30`) and **3 open intervals** (`T(29) in [11, 12]`, `T(38) in [13, 14]`, `T(47) in [15, 16]`). The remaining **33 exact values** across `T(9)` through `T(50)` are strictly new within our search coverage: 27 combine the volume lower bound with strictly tighter torus witnesses, and 6 (`n = 9, 12, 15, 18, 22, 34`) require exhaustive non-volume-bound impossibility proofs.

| Exact `b(T(n))` | Strictly new exact sides (33 total) | Volume + ESA implied sides (6 total) | Lower-bound proof types |
|---|---|---|---|
| 6 | 9, 11 | 10 | Exhaustive (`9`), volume (`10, 11`) |
| 7 | 12, 14 | 13 | Exhaustive (`12`), volume (`13, 14`) |
| 8 | 15, 17 | 16 | Exhaustive (`15`), volume (`16, 17`) |
| 9 | 18, 20, 21 | 19 | Exhaustive (`18`), volume (`19..21`) |
| 10 | 22, 23, 24, 25 | - | Exhaustive (`22`), volume (`23..25`) |
| 11 | 27, 28 | 26 | Volume (`26..28`) |
| 12 | 31, 32, 33 | 30 | Volume (`30..33`) |
| 13 | 34, 35, 36, 37 | - | Exhaustive disjoint tiling (`34`, surplus `0`), volume (`35..37`) |
| 14 | 39, 40, 41, 42 | - | Volume (`39..42`) |
| 15 | 43, 44, 45, 46 | - | Volume (`43..46`) |
| 16 | 48, 49, 50 | - | Volume (`48..50`) |

Open intervals (all 3 implied by volume lower bound + ESA 2024 grid upper bound): `T(29) in [11, 12]`, `T(38) in [13, 14]`, and `T(47) in [15, 16]`. Bounded searches at the lower endpoints left 3, 5, and 10 uncovered vertices respectively; they do not prove impossibility.

For the 6 non-volume-bound sides (`9, 12, 15, 18, 22, 34`), impossibility of `k = b(T(n)) - 1` is proved exhaustively by two independent programs: [exact.cpp](../verifier/exact.cpp) (C++20 bitset branching with translation fixing `c_{k-1} = (0,0)` and `D_4` reduction of `c_{k-2}`) and [audit_lower.py](../verifier/audit_lower.py) (independent Python BFS balls using translation-only symmetry, debiting overlaps against volume surplus, and intersecting compatible disjoint-ball sets for the zero-surplus case `T(34), k = 12`).

## Verification and Reproduction

Run from the repository root with Python 3.9+ and a C++20 compiler (no third-party packages or external solvers required):

```bash
python3 verifier/audit.py
shasum -a 256 -c SHA256SUMS.txt
python3 verifier/verify.py witnesses/G66_20.txt witnesses/T11_6.txt
python3 verifier/replay.py
```

The offline audit verifies the `G(4)` calibration control, rejects all 13/13 hostile negative controls (6 witness mutations + 7 lower-bound certificate mutations) plus malformed inputs, verifies all 22 grid witnesses, all 17 single-matrix certificates, all 5 `D_4` branch proofs (`2,130` canonical orbits), all 42 torus witnesses, and all 6 non-volume-bound exhaustive torus proofs via both C++20 and Python BFS. See [methods.md](methods.md), [dead_end_ledger.csv](../data/dead_end_ledger.csv), and [prior_art.md](prior_art.md) for full details.
