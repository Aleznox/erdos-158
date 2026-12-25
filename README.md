# Erdős #158 — a 17-element B₂[2] set of diameter 66

A set `A` is **B₂[2]** if every integer has at most two representations
`a + a'` with `a ≤ a'`, `a, a' ∈ A`. Write

```
L_{2,2}(k) = min{ max(A) − min(A) : |A| = k, A is B₂[2] }.
```

The exhaustive classification in submission
[zp4hsg](https://www.erdosproblemaday.com/submission/zp4hsg) on
erdosproblemaday.com gives `L_{2,2}(k)` for `k = 1 … 16`, ending with
`L_{2,2}(16) = 57`. This package extends the table by one step with an
explicit witness:

**Claim: `L_{2,2}(17) ≤ 66`**, witnessed by

```
A = {0, 1, 3, 6, 7, 9, 23, 29, 35, 40, 42, 50, 53, 54, 61, 65, 66}.
```

Its 153 pair sums take 98 distinct values: 55 sums occur twice and 43
occur once; none occurs three times, so `A` is B₂[2] and has diameter 66.

## Verification

```
python3 verify_erdos158.py
```

Standard library only, well under a second. The script checks the witness
by two independent methods (direct pair-sum counting and a search for
three pairs with a common sum), accepts the published `k = 16` optimum
as a positive control, rejects `{0,1,2,3,4}` (where `4 = 0+4 = 1+3 = 2+2`)
as a negative control, and checks that no extra point in `[-10, 76]` can
be adjoined to the witness. It ends with `PASS`/`FAIL`.

## Scope

This is one finite upper bound. It does **not** determine `L_{2,2}(17)`
exactly (deleting an endpoint of a 17-set and using `L_{2,2}(16) = 57`
only gives `L_{2,2}(17) ≥ 58`), and it says nothing about the asymptotic
question in Erdős #158, which remains open. The witness was found by
local search (min-conflicts); how it was found is irrelevant to checking
it. No value or bound for `k = 17` was located on the problem page, in
submission zp4hsg, or in web/OEIS searches on 24 December 2026; no claim
of absolute bibliographic novelty is made.

## Prior work

The identical set, with a claim that diameter 66 is exact, was posted about six hours before this submission in rolottr/erdos-158-b2-2-frontier. Credit for priority goes there; this repository is an independent confirmation.

## License

MIT. Copyright (c) 2026 Aleznox.
