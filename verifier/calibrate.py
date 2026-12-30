"""Generate and verify the 4x4 grid positive and negative control files."""
from itertools import permutations
from pathlib import Path
from verify import check

VERIFIER_DIR = Path(__file__).resolve().parent

vertices = list(range(16))


def d(i, j):
    return abs(i // 4 - j // 4) + abs(i % 4 - j % 4)


def encode(a):
    return 'G 4 4\n' + ''.join(f'{v // 4} {v % 4}\n' for v in a)


def main():
    good = bad = None
    for a in permutations(vertices, 4):
        if any(d(a[i], a[j]) < j - i for j in range(4) for i in range(j)):
            continue
        missed = [v for v in vertices if all(d(v, a[i]) > 3 - i for i in range(3))]
        if missed == [a[-1]]:
            for w in vertices:
                if d(w, a[-1]) == 1 and all(d(w, a[i]) >= 3 - i for i in range(3)):
                    good, bad = encode(a), encode((*a[:3], w))
                    break
            else:
                continue
            break
    (VERIFIER_DIR / 'control.txt').write_text(good)
    (VERIFIER_DIR / 'corrupt.txt').write_text(bad)
    print('PASS', check(good, ('G', 4, 4)))
    try:
        check(bad)
    except ValueError as e:
        if 'missing 1 ' not in str(e):
            raise
        print('REJECT', e)
    else:
        raise RuntimeError('accepted corruption')


if __name__ == '__main__':
    main()
