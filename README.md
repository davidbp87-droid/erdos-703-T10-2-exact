# Erdős Problem #703 ($250): exact T(10,2)=271

Finite partial advance only. This does not solve #703 (whose asymptotic
question was answered by Frankl–Rödl), and no prize eligibility is claimed.

Let T(n,r) be the maximum size of a family F of subsets of an n-set with
|A∩B| ≠ r for all A,B ∈ F, including A=B (so no member has size r).
This is the convention of the prior verified table
(davidbp87-droid/erdos-703-exact-small-T, EPAD VERIFIED 2026-12-27),
which gave T(n,2)=5,7,12,19,37,67,140 for n=3..9 and
T(n,3)=12,18,29,43,74,120 for n=4..9.

## Claim
T(10,2) = 271.

Construction (271): all sets of size <2 (11 sets) together with all A with
|A∖{1}| ≥ 6 (2·(C(9,6)+C(9,7)+C(9,8)+C(9,9)) = 260 sets).
Intersections: small–small and small–big have size ≤1; big–big meet in
≥6+6−9=3 points outside {1}. So no intersection has size exactly 2.
This is the Frankl–Füredi construction.

Upper bound (271): split F by whether members contain element 1.
Members not containing 1 form a 2-avoiding family on 9 points, so ≤T(9,2)=140
(prior table above, EPAD-verified; solver-based upper bound there).
Members containing 1, with 1 deleted, form a 1-avoiding family on 9 points,
so ≤T(9,1)=131 (Frankl 1977; construction size
1+C(9,6)+C(9,7)+C(9,8)+C(9,9)=131).
Hence |F| ≤ 140+131 = 271. ∎

No claim for T(10,3) (232 ≤ T(10,3) ≤ 260 by the Frankl–Füredi construction
and the same split using T(9,3)=120, T(9,2)=140; a MILP attempt in this
session did not close it within its stop condition) or n≥11.

## Prior work / novelty (checked 2026-12-28 before computing/publishing)
Frankl (1977) T(n,1); Frankl–Füredi (1984) extremal family for fixed r,
large n; Frankl–Rödl (1987) answered the exponential-bound question.
OEIS A390645 (triangle for a variant convention: its T(n,n)=2^n, i.e.
distinct pairs only, so values differ; b-file is synthesized from the
entry, Links are the three papers + problem page) — no T(10,2)=271 under
the present convention located there. EPAD #703: only the prior David
Balsa submission (n≤9) located. Zenodo API returned 504 and DataCite/web
searches located no Dec-2026 exact-value claim for n=10; teorth issues
search located no #703 issue. Negative search is not proof of priority;
small cases may have been computed before unrecorded.

## Verification
    nice -n 10 ./run.sh
verify.py (bitmask, construction + bound arithmetic + 2 negative controls)
and verify2.py (independent set-based implementation) both PASS.
The only external inputs are T(9,2)=140 (prior verified table) and
Frankl's T(9,1)=131.

## Disclosure
Signed David Balsa <davidbp87@gmail.com>, publication consent yes.
Prepared with AI assistance (Muse (Meta) Spark 1.3). David Balsa
authorised this work and did not personally check the mathematics.
Not peer reviewed.
