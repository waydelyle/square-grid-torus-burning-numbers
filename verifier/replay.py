"""Reproduce each successful search witness and branched certificate byte for byte."""
import csv
from hashlib import sha256
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

VERIFIER_DIR = Path(__file__).resolve().parent
REPO_ROOT = VERIFIER_DIR.parent


def replay():
    with TemporaryDirectory() as temp:
        for name in ['search', 'branch']:
            run(
                ['c++', '-std=c++20', '-O3', str(VERIFIER_DIR / f'{name}.cpp'), '-o', f'{temp}/{name}'],
                check=True,
            )

        def match(args, path):
            data = check_output(args, stderr=-1)
            if data != path.read_bytes():
                raise RuntimeError(f'Byte mismatch for {path}')
            rel = path.relative_to(REPO_ROOT)
            print('MATCH', rel, sha256(data).hexdigest(), flush=True)

        seeds_csv = REPO_ROOT / 'data' / 'search_seeds.csv'
        with seeds_csv.open(newline='') as f:
            for row in csv.DictReader(f):
                args = [
                    row['graph'],
                    row['side'],
                    row['rounds'],
                    row['seed'],
                    row['restarts'],
                    row['moves'],
                ]
                match([f'{temp}/search', *args], REPO_ROOT / row['witness'])

        for n, k, iters in [(43, 15, 500), (52, 17, 12000), (57, 18, 6000), (62, 19, 6000), (67, 20, 5000)]:
            seed_file = REPO_ROOT / 'certificates' / f'seed{n}.txt'
            branch_file = REPO_ROOT / 'certificates' / f'branch{n}.txt'
            match([f'{temp}/branch', str(n), str(k), str(iters), str(seed_file)], branch_file)


if __name__ == '__main__':
    replay()
