# Exact Burning Numbers and Integer-Weight Certificates for Square Grids and Square Tori

Exact burning numbers, explicit ignition sequences, and solver-independent infeasibility certificates for two-dimensional square grids $G(n) = P_n \square P_n$ and square tori $T(n) = C_n \square C_n$.

## Summary of Results

1. **Nineteen new exact square-grid burning numbers** closing all remaining open intervals from Pereira, de Rezende, Yunes, and Morato (ESA 2024, Table 5 and p. 15) beyond previously determined values:
   - `b(G(43)) = 16`
   - `b(G(48)) = b(G(49)) = 17`
   - `b(G(52)) = ... = b(G(56)) = 18`
   - `b(G(57)) = ... = b(G(59)) = 19`
   - `b(G(62)) = ... = b(G(66)) = 20`
   - `b(G(67)) = ... = b(G(69)) = 21`
2. **Solver-independent integer-weight certificates for three previously determined square-grid values (`n = 60, 61, 70`):**
   - `b(G(60)) = 19` and `b(G(70)) = 21` were previously solved to optimality via Gurobi ILP-COV by Garcia-Diaz and Cornejo-Acosta (`arXiv:2401.07577v2`, Jun 2024; *Computing* 107(3), Mar 2025, DOI `10.1007/s00607-025-01436-9`) and reproduced alongside `b(G(80)) = 23` and `b(G(90)) = 25` by Cajica-Maceda et al. (`arXiv:2511.18292`, Nov 2025; *Mathematics* 14(6), 1011, Mar 2026, DOI `10.3390/math14061011`).
   - `b(G(61)) = 19` follows immediately from `b(G(60)) = 19`, grid monotonicity `b(G(n)) <= b(G(n+1))`, and the ESA 2024 Table 5 upper bound `19`.
   - Because earlier determinations for `n = 60, 70` rest on floating-point MIP solver verdicts without published infeasibility certificates, this repository supplies explicit nonnegative integer-weight certificates and legal witnesses for `n = 60, 61, 70` as well as all 19 newly closed sides. Note that published exact values already reach `b(G(80)) = 23` and `b(G(90)) = 25` (`arXiv:2511.18292`), so `n = 70` is not the computational frontier.
3. **Thirty-three strictly new exact square-torus burning numbers** across `T(9)` through `T(50)` (27 combining volume lower bounds with strictly tighter torus witnesses plus 6 non-volume-bound exhaustive impossibility proofs for `T(9), T(12), T(15), T(18), T(22), T(34)`), alongside 6 exact values (`n = 10, 13, 16, 19, 26, 30`) and 3 open intervals (`T(29) in [11,12]`, `T(38) in [13,14]`, `T(47) in [15,16]`) implied by ball volume plus ESA 2024 grid upper bounds.
4. **Concrete correction to MathWorld's displayed torus formula:** Wolfram MathWorld's *Burning Number* table displays `1 + ceil(n/2)` for `C_n square C_n`. Linear growth was already refuted asymptotically by Mitsche, Pralat, and Roshanbin (`arXiv:1505.03052`, Cor. 4.1) and Blanc and Contat (`arXiv:2509.02562`, *Random Structures & Algorithms* 2026), and ESA 2024 grid values already refute `1 + ceil(n/2)` for `n = 13` and `n = 15..50` via `b(T(n)) <= b(G(n))`. Our torus witnesses add `n = 11` (`b(T(11)) = 6 < 7`) and `n = 14` (`b(T(14)) = 7 < 8`) as explicit counterexamples independent of ESA grid bounds.

![First arrival times on G(66) and square-grid burning numbers](figures/diagnostic.png)

## Lower-Bound Method

The grid lower-bound criterion is weak LP duality for the relaxed ball-covering problem: for any target set `U` and nonnegative integer weights `w: U -> Z_{>= 0}`, if `sum_{v in U} w(v) > sum_{r in R} max_{c in V} w(U intersect B(c, r))`, then no cover of `U` by balls of radii `R` exists. Continuous budgeted duality of the same form was recently established for burning on metric trees (`arXiv:2608.18967`, Aug 2026). The methodological contribution here is the explicit construction and verification of integer grid weight certificates: 17 single-matrix certificates plus 5 `D_4`-symmetric first-ignition branch decompositions covering all `2,130` canonical orbits (`n = 43, 52, 57, 62, 67`). Every certificate is checked in exact 64-bit integer arithmetic with zero floating-point solver dependency.

## Repository Layout

- `paper/summary.md` - Complete mathematical summary, exact tables, and verification overview.
- `paper/methods.md` - File formats, exact verification algorithms, and reproduction instructions.
- `paper/prior_art.md` - Literature comparison, previously determined values, and search coverage limits.
- `data/dead_end_ledger.csv` - Instance-by-instance ledger covering controls, 22 square grids, and 42 square tori.
- `data/search_seeds.csv` - Exact deterministic RNG seeds and parameters for reproducing all 64 witnesses byte-for-byte.
- `certificates/` - All single-matrix (`dual*.txt`, `band*.txt`) and `D_4`-branched (`seed*.txt`, `branch*.txt`) integer dual certificates.
- `witnesses/` - All 64 explicit legal burning sequences (`G43_16.txt` to `G70_21.txt`, `T9_6.txt` to `T50_16.txt`).
- `verifier/` - Standalone C++20 and Python standard-library verifiers (`audit.py`, `audit_lower.py`, `verify.py`, `check_grid.cpp`, `branch.cpp`, `exact.cpp`, `search.cpp`, `calibrate.py`, `replay.py`, `control.txt`, `corrupt.txt`).
- `figures/` - Plotting script (`figure.py`) and rendered diagnostic figure (`diagnostic.png`).
- `SHA256SUMS.txt` - SHA-256 checksums for all tracked repository files.

## Quick Verification

Requires Python 3.9+ and a C++20 compiler (no third-party Python packages or external solvers required for verification):

```bash
# Run full offline audit (22 grid witnesses, 17 single-matrix + 5 D_4 branch proofs,
# 42 torus witnesses, 6 exhaustive torus impossibility proofs, 13/13 hostile negative controls)
python3 verifier/audit.py

# Verify SHA-256 integrity of all files
shasum -a 256 -c SHA256SUMS.txt

# Verify individual witnesses directly
python3 verifier/verify.py witnesses/G66_20.txt witnesses/T11_6.txt

# Optional: byte-for-byte replay of all 64 witnesses and 5 branched certificates from seeds
python3 verifier/replay.py
```

To regenerate `figures/diagnostic.png` (requires Pillow):

```bash
python3 figures/figure.py
```

## Author and License

- **Author:** Wayde Lyle, Independent (Isle of Man), ORCID `0009-0002-3379-4540`
- **License:** MIT License (see [LICENSE](LICENSE))
