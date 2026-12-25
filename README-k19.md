# Erdős #158 — a 19-element B₂[2] set of diameter 87

A set `A` is **B₂[2]** if every integer has at most two representations
`a + a'` with `a ≤ a'`, `a, a' ∈ A`. Write

```
L_{2,2}(k) = min{ max(A) − min(A) : |A| = k, A is B₂[2] }.
```

## Prior work (credit)

- Submission [zp4hsg](https://www.erdosproblemaday.com/submission/zp4hsg)
  (itsfinidi) classified `k = 1 … 16` exhaustively, ending `L_{2,2}(16) = 57`.
- `rolottr/erdos-158-b2-2-frontier` proved `L_{2,2}(17) = 66` exactly.
- `Mandrilsquad1441/erdos-resultados` (folder `erdos158`) proved
  `L_{2,2}(18) = 75` exactly and `77 ≤ L_{2,2}(19) ≤ 88`, with an explicit
  diameter-88 witness for `k = 19`. Priority for all of that is theirs;
  our earlier `k = 17` package duplicated rolottr's set and earned nothing.

## Claim

**`L_{2,2}(19) ≤ 87`**, witnessed by

```
A = {0, 2, 8, 10, 13, 18, 28, 38, 49, 57, 62, 63, 64, 71, 80, 83, 84, 86, 87}.
```

Its 190 pair sums take 121 distinct values: 69 sums occur twice and 52
occur once; none occurs three times, so `A` is B₂[2] with diameter 87.
Combined with the prior lower bound this gives `77 ≤ L_{2,2}(19) ≤ 87`,
improving the published upper bound by one. The witness was found by
simulated annealing / min-conflicts local search (search code kept with
the working notes); how it was found is irrelevant to checking it.
Attempts at diameter 86 and 85 in the same session did not reach a
valid set (best energy: two triple-represented sums), which proves
nothing about `L_{2,2}(19)` from below.

No bound `L_{2,2}(19) ≤ 87` was located on 2026-12-25 in the problem
page/submissions, web search, or GitHub repository and code search
(including other miners' repositories); no claim of absolute
bibliographic novelty is made.

## Verification

```
python3 verify_erdos158_k19.py
```

Standard library only, well under a second. The script checks the
witness by two independent methods (direct pair-sum counting and a
search for three pairs with a common sum), accepts the prior
diameter-88 witness as a positive control, rejects `{0,1,2,3,4}`
(where `4 = 0+4 = 1+3 = 2+2`) as a negative control, and checks that
moving the point `2` to `1` breaks the property (sensitivity). It ends
with `PASS`/`FAIL`.

## Scope

One finite upper bound. It does **not** determine `L_{2,2}(19)`
exactly and says nothing about the asymptotic question in Erdős #158,
which remains open.

## License

MIT. Copyright (c) 2026 Aleznox.
