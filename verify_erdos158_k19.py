#!/usr/bin/env python3
"""Verify the Erdős #158 finite claim L_{2,2}(19) <= 87.

A set A is B_2[2] if every integer has at most two representations
a+a' with a<=a', a,a' in A.  L_{2,2}(k) is the minimum diameter
max(A)-min(A) over B_2[2] sets A with |A|=k.

Claim checked here: the explicit 19-element set below has diameter 87
and is B_2[2], hence L_{2,2}(19) <= 87.  This improves by one the
upper bound 88 in Mandrilsquad1441/erdos-resultados (erdos158),
which also proved L_{2,2}(18)=75 and 77<=L_{2,2}(19)<=88; credit for
that prior work is theirs.  No exactness is claimed here.
Standard library only; runs in well under a second.
"""
from collections import Counter
import itertools
import sys

WITNESS = [0, 2, 8, 10, 13, 18, 28, 38, 49, 57, 62, 63, 64, 71, 80, 83, 84, 86, 87]
# Prior published k=19 witness of diameter 88 (Mandrilsquad1441),
# used only as a positive control.
CONTROL_88 = [0, 1, 2, 3, 5, 7, 12, 17, 35, 37, 46, 50, 58, 59, 66, 74, 77, 85, 88]
# Negative control: 4 = 0+4 = 1+3 = 2+2 has three representations.
BAD = [0, 1, 2, 3, 4]


def pair_sum_counts(A):
    return Counter(a + b for i, a in enumerate(A) for b in A[i:])


def is_b22_by_counts(A):
    return max(pair_sum_counts(A).values()) <= 2


def is_b22_by_triples(A):
    """Independent check: no three distinct pairs share a sum."""
    pairs = [(a, b) for i, a in enumerate(A) for b in A[i:]]
    for p, q, r in itertools.combinations(pairs, 3):
        if p[0] + p[1] == q[0] + q[1] == r[0] + r[1]:
            return False
    return True


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(("PASS" if cond else "FAIL"), name)
        ok = ok and cond

    A = WITNESS
    check("witness has 19 distinct elements", len(A) == 19 and len(set(A)) == 19)
    check("witness diameter is 87", max(A) - min(A) == 87)
    counts = pair_sum_counts(A)
    check("190 pair sums counted", sum(counts.values()) == 19 * 20 // 2)
    check("every sum has at most 2 representations (count method)",
          max(counts.values()) <= 2)
    check("no three pairs share a sum (independent triple method)",
          is_b22_by_triples(A))
    print("representation histogram:",
          dict(sorted(Counter(counts.values()).items())))
    check("positive control: prior diameter-88 witness is B_2[2]",
          len(CONTROL_88) == 19 and max(CONTROL_88) - min(CONTROL_88) == 88
          and is_b22_by_counts(CONTROL_88) and is_b22_by_triples(CONTROL_88))
    check("negative control: {0,1,2,3,4} is rejected",
          not is_b22_by_counts(BAD) and not is_b22_by_triples(BAD))
    # Sensitivity: moving the point 2 to 1 must break B_2[2].
    perturbed = sorted(1 if x == 2 else x for x in A)
    check("sensitivity: witness with 2 moved to 1 is rejected",
          len(set(perturbed)) == 19 and not is_b22_by_counts(perturbed))

    print("CLAIM: L_{2,2}(19) <= 87" if ok else "CLAIM NOT VERIFIED")
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
