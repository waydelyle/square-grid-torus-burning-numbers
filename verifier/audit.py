"""Full offline verification suite using only the Python standard library and C++20.

Run from the repository root (`python3 verifier/audit.py`) or from `verifier/`.
Verifies:
- Calibration control and 13 hostile negative controls (6 witness + 7 lower-bound)
- All 22 square-grid burning witnesses (19 new exact + 3 previously determined)
- All 17 primary single-matrix integer-weight certificates and all 5 D_4 branch proofs (2,130 canonical orbits)
- All 42 square-torus witnesses (39 exact + 3 open intervals)
- All 6 non-volume-bound exhaustive torus impossibility proofs via both C++20 and independent Python BFS
"""
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import sys

VERIFIER_DIR = Path(__file__).resolve().parent
REPO_ROOT = VERIFIER_DIR.parent
CERT_DIR = REPO_ROOT / 'certificates'
WITNESS_DIR = REPO_ROOT / 'witnesses'

if str(VERIFIER_DIR) not in sys.path:
    sys.path.insert(0, str(VERIFIER_DIR))

from verify import check


def must(ok, msg='failed consistency check'):
    if not ok:
        raise RuntimeError(msg)


def compile_cpp(name, folder):
    exe = str(Path(folder) / name)
    run(['c++', '-std=c++20', '-O3', str(VERIFIER_DIR / f'{name}.cpp'), '-o', exe], check=True)
    return exe


def reject_cmd(args):
    r = run(args, capture_output=True)
    must(r.returncode == 1, f'Expected exit code 1, got {r.returncode} for {args}')


def reject_witness(raw, label):
    try:
        check(raw)
    except ValueError as e:
        print(f'REJECT negative control [{label}]: {e}')
        return
    raise RuntimeError(f'Accepted hostile witness mutation: {label}')


def main():
    # 0. Positive calibration control and corrupted control file
    print('Calibration', check((VERIFIER_DIR / 'control.txt').read_text(), ('G', 4, 4)))
    try:
        check((VERIFIER_DIR / 'corrupt.txt').read_text())
    except ValueError as e:
        must('missing 1 ' in str(e))
        print('REJECT control mutation:', e)
    else:
        raise RuntimeError('accepted corrupted control')

    # 1. Six hostile witness negative controls
    g66_lines = (WITNESS_DIR / 'G66_20.txt').read_text().splitlines()
    t11_lines = (WITNESS_DIR / 'T11_6.txt').read_text().splitlines()

    # Control 1: shift last coordinate of G66_20 by 1 cell (6 0 -> 7 0)
    c1 = '\n'.join(g66_lines[:-1] + ['7 0']) + '\n'
    reject_witness(c1, '1/13 G66_20 shifted last source')

    # Control 2: premature reuse s_2 = s_1 on T11_6
    c2 = '\n'.join([t11_lines[0], t11_lines[1], t11_lines[1], *t11_lines[3:]]) + '\n'
    reject_witness(c2, '2/13 T11_6 premature reuse s_2=s_1')

    # Control 3: premature ignition via fire spread on G66_20 (d(s_1, s_3) = 1 < 2)
    c3 = '\n'.join([g66_lines[0], g66_lines[1], g66_lines[2], '35 52', *g66_lines[4:]]) + '\n'
    reject_witness(c3, '3/13 G66_20 premature spread d(s_1,s_3)=1<2')

    # Control 4: out-of-bounds coordinate (-1, 0) on T11_6
    c4 = '\n'.join([t11_lines[0], '-1 0', *t11_lines[2:]]) + '\n'
    reject_witness(c4, '4/13 T11_6 out-of-bounds coordinate')

    # Control 5: truncated sequence (5 sources for k=6) on T11_6
    c5 = '\n'.join(t11_lines[:-1]) + '\n'
    reject_witness(c5, '5/13 T11_6 truncated sequence')

    # Control 6: full 16/16 cover on G4 k=5 with premature s_5 = (0, 0)
    c6 = 'G 4 5\n0 0\n0 2\n3 2\n2 3\n0 0\n'
    reject_witness(c6, '6/13 G4 k=5 premature 5th ignition')

    with TemporaryDirectory() as tmp:
        exe = compile_cpp('check_grid', tmp)
        grid = {43: 16, 48: 17, 49: 17, 52: 18, 57: 19, 62: 20, 67: 21, 68: 21}
        for n in [53, 54, 55, 56, 58, 59, 60, 61, 63, 64, 65, 66, 69, 70]:
            grid[n] = 18 if n < 57 else 19 if n < 62 else 20 if n < 67 else 21

        for n, k in sorted(grid.items()):
            if n in (43, 52, 57, 62, 67):
                files = [str(CERT_DIR / f'seed{n}.txt'), str(CERT_DIR / f'branch{n}.txt')]
            elif n in (48, 68):
                files = [str(CERT_DIR / f'dual{n}.txt')]
            else:
                files = [str(CERT_DIR / f'band{n}.txt')]
            print(check_output([exe, str(n), str(k - 1), *files], text=True).strip(), flush=True)
            print('PASS', check((WITNESS_DIR / f'G{n}_{k}.txt').read_text(), ('G', n, k)))

        # 2. Seven hostile lower-bound negative controls (plus extra field check)
        altered = Path(tmp) / 'mutation.txt'
        seed43 = str(CERT_DIR / 'seed43.txt')
        branch43_lines = (CERT_DIR / 'branch43.txt').read_text().splitlines()

        # Control 7: drop 1 canonical orbit from branch43
        altered.write_text('\n'.join(branch43_lines[:-1]) + '\n')
        reject_cmd([exe, '43', '15', seed43, str(altered)])
        print('REJECT negative control [7/13 branch43 missing canonical orbit]')

        # Control 8: duplicate canonical orbit in branch43
        altered.write_text('\n'.join([branch43_lines[1]] + branch43_lines[1:]) + '\n')
        reject_cmd([exe, '43', '15', seed43, str(altered)])
        print('REJECT negative control [8/13 branch43 duplicate canonical orbit]')

        # Control 9: inject negative weight -1 into band66
        band66_vals = (CERT_DIR / 'band66.txt').read_text().split()
        band66_vals[0] = '-1'
        altered.write_text(' '.join(band66_vals) + '\n')
        reject_cmd([exe, '66', '19', str(altered)])
        print('REJECT negative control [9/13 band66 negative weight]')

        # Control 10: inject negative weight -1 outside masked ball in branch43
        neg_lines = list(branch43_lines)
        for idx, ln in enumerate(neg_lines):
            parts = ln.split()
            if parts[0] == '7' and parts[1] == '8':
                parts[4] = '-1'  # cell (0,0), dist to (7,8) is 15 >= 15 (unmasked)
                neg_lines[idx] = ' '.join(parts)
                break
        altered.write_text('\n'.join(neg_lines) + '\n')
        reject_cmd([exe, '43', '15', seed43, str(altered)])
        print('REJECT negative control [10/13 branch43 negative unmasked weight]')

        # Control 11: zero out weights in dual48 until gap <= 0
        dual48_vals = (CERT_DIR / 'dual48.txt').read_text().split()
        for i in range(100):
            dual48_vals[i] = '0'
        altered.write_text(' '.join(dual48_vals) + '\n')
        reject_cmd([exe, '48', '16', str(altered)])
        print('REJECT negative control [11/13 dual48 zeroed weights gap<=0]')

        # Control 12: subtract exact min_gap (7605) from unmasked cell (7,24) on branch43 min-gap line (7,8)
        sub_lines = list(branch43_lines)
        for idx, ln in enumerate(sub_lines):
            parts = ln.split()
            if parts[0] == '7' and parts[1] == '8':
                cell_idx = 4 + 7 * 43 + 24
                parts[cell_idx] = str(int(parts[cell_idx]) - 7605)
                sub_lines[idx] = ' '.join(parts)
                break
        altered.write_text('\n'.join(sub_lines) + '\n')
        reject_cmd([exe, '43', '15', seed43, str(altered)])
        print('REJECT negative control [12/13 branch43 min_gap reduced to 0]')

        # Control 13: all-zero weight matrix for G48
        altered.write_text('0 ' * (48 * 48) + '\n')
        reject_cmd([exe, '48', '16', str(altered)])
        print('REJECT negative control [13/13 G48 all-zero weights]')

        # Bonus malformed-line check: extra trailing field in branch43
        altered.write_text('\n'.join([branch43_lines[0] + ' 1'] + branch43_lines[1:]) + '\n')
        reject_cmd([exe, '43', '15', seed43, str(altered)])
        print('REJECT malformed check [extra field in branch43]')

        # 3. All 42 square-torus witnesses (39 exact + 3 open intervals)
        for n in range(9, 51):
            low = 1
            while 2 * low ** 3 + low < 3 * n * n:
                low += 1
            k = low + int(n in (9, 12, 15, 18, 22, 29, 34, 38, 47))
            print('PASS', check((WITNESS_DIR / f'T{n}_{k}.txt').read_text(), ('T', n, k)))

        sys.stdout.flush()
        # 4. All 6 non-volume-bound exhaustive torus impossibility proofs
        run([compile_cpp('exact', tmp)], check=True)
        run([sys.executable, str(VERIFIER_DIR / 'audit_lower.py')], check=True)

    print('PASS 22 grid equalities (19 new exact, 3 certified prior), 39 torus equalities (33 new exact, 6 volume+ESA), 3 torus intervals, 13/13 hostile negative controls')


if __name__ == '__main__':
    main()
