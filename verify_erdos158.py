#!/usr/bin/env python3
"""Verify the Erdős #158 finite claim L_{2,2}(17) <= 66.

A set A is B_2[2] if every integer has at most two representations
a+a' with a<=a', a,a' in A.  L_{2,2}(k) is the minimum diameter
max(A)-min(A) over B_2[2] sets A with |A|=k.

Claim checked here: the explicit 17-element set below has diameter 66
and is B_2[2], hence L_{2,2}(17) <= 66.  No exactness is claimed.
Standard library only; runs in well under a second.
"""
from collections import Counter
import itertools
import sys

WITNESS = [0, 1, 3, 6, 7, 9, 23, 29, 35, 40, 42, 50, 53, 54, 61, 65, 66]
# Published optimum for k=16 (submission zp4hsg), used only as a
# positive control that the checker accepts a known B_2[2] set.
CONTROL_16 = [0, 1, 3, 4, 16, 19, 21, 24, 28, 34, 43, 45, 50, 51, 56, 57]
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
    check("witness has 17 distinct elements", len(A) == 17 and len(set(A)) == 17)
    check("witness diameter is 66", max(A) - min(A) == 66)
    counts = pair_sum_counts(A)
    check("153 pair sums counted", sum(counts.values()) == 17 * 18 // 2)
    check("every sum has at most 2 representations (count method)",
          max(counts.values()) <= 2)
    check("no three pairs share a sum (independent triple method)",
          is_b22_by_triples(A))
    print("representation histogram:",
          dict(sorted(Counter(counts.values()).items())))
    check("positive control: published k=16 optimum is B_2[2]",
          is_b22_by_counts(CONTROL_16) and is_b22_by_triples(CONTROL_16))
    check("negative control: {0,1,2,3,4} is rejected",
          not is_b22_by_counts(BAD) and not is_b22_by_triples(BAD))
    # Sensitivity: adjoining any single extra point in [-10, 76] to the
    # witness must break B_2[2] or duplicate an element (maximality in
    # that window; not part of the claim, just a checker sanity test).
    extra_ok = [x for x in range(-10, 77)
                if x not in A and is_b22_by_counts(sorted(A + [x]))]
    print("extra points in [-10,76] that could be adjoined:", extra_ok)
    check("sensitivity: no extra point in [-10,76] can be adjoined",
          extra_ok == [])

    print("CLAIM: L_{2,2}(17) <= 66" if ok else "CLAIM NOT VERIFIED")
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
