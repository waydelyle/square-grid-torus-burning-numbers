# Reproduction and Verification Notes

All proof inputs are plain text. Run commands from the repository root. The default offline verification suite ([verifier/audit.py](../verifier/audit.py)) depends only on the Python 3.9+ standard library and a C++20 compiler; it requires no NumPy, SciPy, Pillow, external MIP/SAT solver, precompiled binaries, or network access.

## File Formats and Proof Inputs

* **Burning witnesses (`witnesses/*.txt`):** Line 1 is `G n k` (square grid `P_n square P_n`) or `T n k` (square torus `C_n square C_n`). The next `k` lines give zero-based `(row, col)` ignition coordinates in order `1..k`. [verifier/verify.py](../verifier/verify.py) builds explicit undirected adjacency lists, runs BFS from every source to check all `k(k-1)/2` pairwise legality inequalities `d(s_i, s_j) >= j - i`, simulates simultaneous round-by-round burning, and confirms `n^2/n^2` coverage.
* **Single-matrix grid certificates (`certificates/dual*.txt`, `certificates/band*.txt`):** Each file contains `n^2` nonnegative integers in row-major order, each bounded in `[0, 10^9]`. Primary single-matrix proofs use `certificates/dual48.txt` and `certificates/dual68.txt`, plus `certificates/band{n}.txt` for `n in {49, 53..56, 58..61, 63..66, 69, 70}`. Additional comparison duals (`dual49, 53, 56, 58, 61, 63, 67, 69, 70` and `band67`) are retained in `certificates/` for reference.
* **`D_4` first-ignition branch certificates (`certificates/seed{n}.txt` + `certificates/branch{n}.txt`):** Used for the five threshold sides `n in {43, 52, 57, 62, 67}`. Each line of `branch{n}.txt` begins with `x y iteration claimed_gap` for a canonical first-ball center `0 <= x <= y <= floor((n - 1)/2)`. When `iteration == 0`, the residual weights come from masking `B((x, y), k - 1)` out of `seed{n}.txt`. When `iteration > 0`, the line carries `n^2` integer weights directly. [verifier/check_grid.cpp](../verifier/check_grid.cpp) always masks `B((x, y), k - 1)`, checks `0 <= w <= 10^9`, evaluates all `c in V` for radii `0..k - 2` by exact clipped row prefix sums in original coordinates, confirms `mass - budget == claimed_gap > 0`, and verifies that all `n^2` grid cells map onto an orbit covered exactly once (`253 + 351 + 435 + 496 + 595 = 2,130` total orbits).
* **Torus exhaustive lower bounds (`verifier/exact.cpp`, `verifier/audit_lower.py`):** Prove impossibility of `k = b(T(n)) - 1` for the six non-volume-bound cases `(n, k) in {(9, 5), (12, 6), (15, 7), (18, 8), (22, 9), (34, 12)}`. `exact.cpp` uses C++20 bitsets with translation fixing `c_{k-1} = (0, 0)` and `D_4` reduction on `c_{k-2}`. `audit_lower.py` independently constructs BFS balls on explicit adjacency lists using translation-only symmetry, debiting overlaps against volume surplus, and solving the zero-surplus disjoint-tiling case `(34, 12)` by intersecting allowable center bitsets.
* **Calibration and hostile negative controls:** [verifier/control.txt](../verifier/control.txt) reproduces the known `G(4)` optimum `b(G(4)) = 4` (ESA 2024 Table 4), while [verifier/corrupt.txt](../verifier/corrupt.txt) shifts the last ignition by one edge while preserving pairwise legality, leaving exactly 1 vertex unburned. [verifier/audit.py](../verifier/audit.py) additionally runs 13 hostile negative controls (6 witness mutations and 7 lower-bound certificate mutations) plus a malformed-field check and requires every one to be rejected.
* **Parameter ledger and replay seeds (`data/dead_end_ledger.csv`, `data/search_seeds.csv`):** `dead_end_ledger.csv` records every grid and torus instance, prior status, certificate/witness paths, and best uncovered count from bounded failed searches (which are never treated as lower bounds). `search_seeds.csv` stores the exact deterministic Mersenne Twister seeds and parameters used by [verifier/search.cpp](../verifier/search.cpp) to regenerate all 64 witnesses byte-for-byte.

## Offline Verification Commands

Run from the repository root:

```bash
# Full offline verification suite (compiles C++20 verifiers in a temporary directory)
python3 verifier/audit.py

# Check SHA-256 digests for all tracked files
shasum -a 256 -c SHA256SUMS.txt

# Verify individual witness files directly
python3 verifier/verify.py witnesses/G66_20.txt witnesses/T11_6.txt

# Compile and run check_grid directly on single-matrix and branched certificates
c++ -std=c++20 -O3 verifier/check_grid.cpp -o check_grid
./check_grid 66 19 certificates/band66.txt
./check_grid 67 20 certificates/seed67.txt certificates/branch67.txt
rm -f check_grid
```

## Byte-for-Byte Replay of Witnesses and Branch Certificates

To verify that every stored witness (`64/64`) and every stored `D_4` branch proof (`5/5`) reproduces byte-for-byte from `verifier/search.cpp`, `verifier/branch.cpp`, `data/search_seeds.csv`, and `certificates/seed*.txt`:

```bash
python3 verifier/replay.py
```

To regenerate the diagnostic figure (requires Pillow):

```bash
python3 figures/figure.py
```

The figure reads `witnesses/G66_20.txt` and `data/dead_end_ledger.csv`. Panel A renders the 20-round first-burn heatmap on `G(66)` with white dots at the 20 ignition vertices. Panel B plots the 19 newly closed ESA 2024 open intervals (amber bars with teal dots, noting p. 15 monotonicity inferences for `62, 66, 67` and volume lower bounds for `68, 69`) distinctly from the 3 previously determined sides (`60, 61, 70`, plotted as indigo diamonds without open-interval bars). Output resolution is `3,600 x 2,172` pixels at 300 dpi.
