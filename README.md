# Hardin–Barker's trace-array formulas: five states and Flajolet–Sedgewick's word enumeration

**Authors:** Haobo Ma, Wenlin Zhang

For OEIS A185858 and A185859, NAME and FORMULA, revision 9 (17 April 2018), we prove Hardin's empirical recurrences and Barker's generating-function formulas for binary arrays of widths three and four using Flajolet–Sedgewick's weighted-word enumeration (2009, Example III.24, equation (70)) and a five-state matrix, respectively. The width-three recurrence is a(n+2)=4a(n+1)+9a(n), with a(1)=4 and a(2)=22; it also proves Barker's radical expression. The width-four recurrence has characteristic polynomial z^5-6z^4-17z^3+36z^2-24z+6. These formulas determine the first two rows and columns of OEIS A185866. For its entire rectangular table, we prove symmetry and the integrality of the normalization by 128.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24487246](https://doi.org/10.5281/zenodo.24487246)
- Concept DOI: [https://doi.org/10.5281/zenodo.24487245](https://doi.org/10.5281/zenodo.24487245)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin-barker-trace-array-formulas](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin-barker-trace-array-formulas?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hardin–Barker's trace-array formulas: five states and Flajolet–Sedgewick's word enumeration. Mathesis, version 2. https://doi.org/10.5281/zenodo.24487246

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e072713035e715a2a3a08b13040b1d6e5e552731/D5/S3/Combinatorics/TraceArrays/HardinA185858.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e072713035e715a2a3a08b13040b1d6e5e552731/D5/S3/Combinatorics/TraceArrays/HardinA185858.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e072713035e715a2a3a08b13040b1d6e5e552731/D5/S3/Combinatorics/TraceArrays/HardinA185858.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e072713035e715a2a3a08b13040b1d6e5e552731/D5/S3/Combinatorics/TraceArrays/HardinA185858.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/e072713035e715a2a3a08b13040b1d6e5e552731/D5/S3/Combinatorics/TraceArrays/HardinA185858.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
