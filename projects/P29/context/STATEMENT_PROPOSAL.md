# Statement proposals for P29

Two statements, one Lean module each, about natural numbers and lists only, self-contained over Mathlib. Keep
every definition inside the statement's own namespace. Subtraction on ℕ is truncated; the definitions below
rely on that and say where.

`context/StandingLedger.lean` states and proves the same parts under Lean 4.36 with the core library only. It
is a guide: names, `simp` lemmas and `omega` behaviour differ under the pinned toolchain.

## P29.StandingRatchet

Definitions.

- structure Node with fields h w x : ℕ and win : List ℕ (newest reading first).
- listMin : List ℕ → ℕ, with listMin [] = 0, listMin [a] = a, listMin (a :: b :: t) = min a (listMin (b :: t)).
- init (b : ℕ) : Node := ⟨h := b, w := b, win := [b], x := b⟩.
- effReading (n : Node) (cap r : Option ℕ) : ℕ := min n.x n.w when r = none; v when r = some v and
  cap = none; min v (n.h + c) when r = some v and cap = some c.
- step (V : ℕ) (cap : Option ℕ) (n : Node) (r : Option ℕ) : Node, with x' := effReading n cap r,
  win' := (x' :: n.win).take (V + 1), w' := max n.w (listMin win') if win'.length = V + 1 and n.w otherwise,
  h' := max n.h x'.
- run (V : ℕ) (cap : Option ℕ) (b : ℕ) (rs : List (Option ℕ)) : Node := rs.foldl (step V cap) (init b).

Statement: a conjunction of five parts, each for all V, cap, b and rs.

1. Bounds. b ≤ (run V cap b rs).w and (run V cap b rs).w ≤ (run V cap b rs).h.
2. No gain below the baseline. If v ≤ b for every v with some v ∈ rs, then (run V cap b rs).w = b and
   (run V cap b rs).h = b.
3. Persistence. For every node n and reading r: if n.w < (step V cap n r).w then
   (step V cap n r).win.length = V + 1 and (step V cap n r).w ≤ y for every y ∈ (step V cap n r).win.
4. Completeness. For every node n and reading r: if (step V cap n r).win.length = V + 1 then
   listMin (step V cap n r).win ≤ (step V cap n r).w.
5. Ceiling. For every c: (run V (some c) b rs).h ≤ b + rs.length * c.

Check before proposing: part 1 needs the invariant w ≤ h, which a step keeps because
listMin (x' :: l) ≤ x' ≤ max n.h x'. Part 2: the effective reading is at most b in every case (with no
reading it is min n.x n.w ≤ n.w = b), so the window minimum is at most b and w stays b. Part 3: w rises only
in the branch where the window is full, and listMin l ≤ y for every y ∈ l. Part 4 is the definition of w' read
the other way. Part 5 uses w ≤ h for the no-reading case and induction on rs.

Sanity checks to include, as (h, w, x) of the run: V = 2, b = 100, readings 110, 120, 130, 130, 130 give
(130, 130, 130); V = 1, b = 100, readings 40, 70, 100, 100, 100 give (100, 100, 100); V = 2, b = 100,
readings 150, 100, 100, 100 give (150, 100, 100); V = 1, cap 10, b = 100, readings 500, 500, 500 give
(130, 120, 130); V = 1, b = 100, readings 120, none, none, 120, 120 give (120, 120, 120). Negative control to
describe: part 2 fails without its hypothesis (V = 1, b = 100, readings 120, 120 give w = 120).

The rationale must say that the readings are inputs the statement does not check, that a period with no
reading recognises nothing by construction, and that the statement is about the recursion, not about any
ecosystem or any measure of complexity.

## P29.LikeForLikeCover

Definitions.

- structure Acct with fields w x base cls basin repl cover out : ℕ (w the recognised level, x the latest
  reading, cls the condition class with higher better, repl the replacement time in periods).
- gain a := a.w - a.base; reserve r a := gain a * r / 10000; assignable r a := gain a - reserve r a - a.out;
  shortfall a := a.w - a.x; openOb a := shortfall a - a.cover (all truncated).
- coverOK (H r : ℕ) (s d : Acct) (amt : ℕ) : Prop := s.basin = d.basin ∧ d.cls ≤ s.cls ∧ d.repl ≤ H ∧ 0 < amt
  ∧ amt ≤ assignable r s ∧ amt ≤ openOb d (decidable).
- applyCover H r s d amt : Acct × Acct := ({s with out := s.out + amt}, {d with cover := d.cover + amt}) if
  coverOK H r s d amt, and (s, d) otherwise.
- Ledger := ℕ → Acct; upd L i a := fun k => if k = i then a else L k.
- attempt H r L (i, j, amt) := L if i = j, and otherwise upd (upd L i p.1) j p.2 with
  p := applyCover H r (L i) (L j) amt. attempts H r L ts := ts.foldl (attempt H r) L.
- sumOut L n := the sum of (L k).out for k < n, and sumCover L n likewise for cover.

Statement: a conjunction of five parts, each for all H and r.

1. Pair conservation. For all s, d, amt:
   (applyCover H r s d amt).1.out + d.cover = s.out + (applyCover H r s d amt).2.cover.
2. No overspend and no over-cover. For all s, d, amt: if s.out ≤ gain s - reserve r s then
   (applyCover H r s d amt).1.out ≤ gain s - reserve r s; and if d.cover ≤ shortfall d then
   (applyCover H r s d amt).2.cover ≤ shortfall d.
3. Like for like, over any history. For all ts, L and j: if for every i ≠ j either (L i).cls < (L j).cls or
   (L i).basin ≠ (L j).basin, then (attempts H r L ts j).cover = (L j).cover.
4. Irreversibles, over any history. For all ts, L and j: if H < (L j).repl then
   (attempts H r L ts j).cover = (L j).cover.
5. Double entry. For all n, ts and L: if t.1 < n and t.2.1 < n for every t ∈ ts, then
   sumOut (attempts H r L ts) n + sumCover L n = sumOut L n + sumCover (attempts H r L ts) n.

Check before proposing: an attempt changes only `out` of the source and `cover` of the target, so class, basin
and replacement time are the same after any history; that is what lets the hypotheses of parts 3 and 4 carry
through the induction on ts. Part 5: one attempt adds the same amount to one `out` and one `cover` inside the
first n accounts, or changes nothing; state it in additive form to avoid subtraction.

Sanity checks to include, as (source.out, target.cover) after one attempt with H = 50, r = 1000, both accounts
starting with cover = out = 0, written as (w, x, base, cls, basin, repl): source (200, 200, 100, 3, 1, 10) and
target (100, 60, 100, 3, 1, 10), amount 40, give (40, 40); the same with source class 2 and target class 5
give (0, 0); with source basin 2 give (0, 0); with target repl 300 give (0, 0); amount 91 against an
assignable gain of 90 gives (0, 0); amount 41 against an open obligation of 40 gives (0, 0). Negative control
to describe: part 3 fails without its hypothesis (the first check is an accepted cover from an equal class in
the same basin).

The rationale must say that classes, basins and replacement times are inputs; that "like for like" here means
only "same basin and no lower class", which is a coarse stand-in for ecological equivalence; and that the
statement certifies the bookkeeping, not any site, any reading or any arrangement in which cover carries money.

## Next rung: P29.RedundancyBounds (P29-T004, rung extension)

The complexity score multiplies one site-level richness score by connected area and has no term for how much
patches differ from one another. Propose bounds for a redundancy-discounted total. Over ℝ: patches 0, …, n - 1
with weights k i ≥ 0, in a fixed order, and a similarity s i j with 0 ≤ s i j ≤ 1 for j < i. Let
novelty 0 := 1 and, for i ≥ 1, novelty i := 1 - max over j < i of s i j, and
distinct n := the sum over i < n of k i * novelty i. State and specify: (a) distinct n ≤ the sum of k i;
(b) k 0 ≤ distinct n for n ≥ 1; (c) if s n j = 1 for some j < n, then distinct (n + 1) = distinct n (an exact
copy adds nothing); (d) if s i j = 0 for all j < i < n, then distinct n = the sum of k i. Do not claim that
distinct never falls when a patch is inserted earlier in the order or when the order is re-sorted: that is
open, and counterexamples exist for similarity data that no set of compositions could produce. Link the
literature on similarity-sensitive diversity (Leinster and Cobbold 2012) in the rationale and say whether the
bounds are already implied there. Say plainly that the measure is a diagnostic and is not part of any
certified score.

## Third rung: P29.KindSeparatedCover (P29-T005 proposes, P29-T006 proves; rung extension)

The economy and the ecology are accounted on one ledger, but they are not interchangeable: economic gain
must never answer for an ecological shortfall. viridis-eco-funding 0.4.0 adds this as rule L5 and proves it in
`context/StandingLedger.lean` (theorem `economic_cannot_cover_ecological` and the third disjunct of
`like_for_like_forever`). This statement brings it into the record. It must extend P29.LikeForLikeCover, not
restate it.

Definitions. As in P29.LikeForLikeCover, with two changes, all inside the statement's own namespace:

- Acct gains a field kind : ℕ (0 ecological, any other code economic).
- coverOK (H r : ℕ) (s d : Acct) (amt : ℕ) : Prop := (d.kind ≠ 0 ∨ s.kind = 0) ∧ s.basin = d.basin ∧
  d.cls ≤ s.cls ∧ d.repl ≤ H ∧ 0 < amt ∧ amt ≤ assignable r s ∧ amt ≤ openOb d (decidable). Write the kind
  condition as this disjunction, not as an implication.

applyCover, upd, attempt, attempts, sumOut and sumCover are defined exactly as before over the new Acct.

Statement: a conjunction of four parts, each for all H and r.

1. One attempt. For all s, d, amt: if d.kind = 0 and s.kind ≠ 0 then applyCover H r s d amt = (s, d).
2. Over any history. For all ts, L and j: if (L j).kind = 0 and for every i ≠ j either (L i).kind ≠ 0, or
   (L i).cls < (L j).cls, or (L i).basin ≠ (L j).basin, then (attempts H r L ts j).cover = (L j).cover.
   (An ecological node whose only eligible neighbours are economic keeps exactly the cover it had.)
3. Kind is fixed. For all ts, L and k: (attempts H r L ts k).kind = (L k).kind.
4. Double entry still holds. For all n, ts and L: if t.1 < n and t.2.1 < n for every t ∈ ts, then
   sumOut (attempts H r L ts) n + sumCover L n = sumOut L n + sumCover (attempts H r L ts) n.

Check before proposing: an attempt changes only `out` of the source and `cover` of the target, so kind, class,
basin and replacement time are the same after any history (part 3), which is what lets the hypothesis of part 2
carry through the induction on ts. In part 2, an attempt with target j either has source j (no change), or a
source i ≠ j that fails the kind condition, the class condition or the basin condition, so coverOK is false.

Sanity checks to include, as (source.out, target.cover) after one attempt with H = 50, r = 1000, both accounts
starting with cover = out = 0, written as (w, x, base, cls, basin, repl, kind): source
(200, 200, 100, 3, 1, 10, 0) and target (100, 60, 100, 3, 1, 10, 0), amount 40, give (40, 40); source
(200, 200, 100, 5, 1, 10, 1) and that target give (0, 0) (economic gain, higher class, refused); source
(200, 200, 100, 3, 1, 10, 0) and target (100, 60, 100, 3, 1, 10, 1) give (40, 40) (ecological gain may answer
for an economic shortfall); source and target both of kind 1 give (40, 40). Negative control to describe: part 1
fails without its hypothesis (the third check is an accepted cover across kinds).

The rationale must say that kind is an input the statement does not check; that the rule is one-directional by
design (ecological gain may still cover an economic shortfall under the other rules); and that the statement
certifies the bookkeeping, not that any economic reading measures complexity or that any economy behaves as the
ledger describes. Credit the source rule: viridis-eco-funding 0.4.0, rule L5.
