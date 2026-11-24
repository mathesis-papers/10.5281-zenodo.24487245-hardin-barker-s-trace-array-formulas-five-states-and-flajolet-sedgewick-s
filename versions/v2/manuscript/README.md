# Hardin–Barker trace-array formulas

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

For positive integers n, the number of valid (n+2)-by-3 binary arrays is
128 a(n), where a(1)=4, a(2)=22 and a(n+2)=4 a(n+1)+9 a(n). The note proves
the generating function and radical expression conjectured by Colin Barker
in OEIS A185858, FORMULA, revision 9, 17 April 2018. It also determines the
first two rows and columns of A185866. For width four, it proves the
empirical recurrence and generating function in A185859 using a five-state
matrix. For every rectangular dimension it proves symmetry and integrality
of the normalization by 128. The width-three word enumeration is explicitly
credited to Flajolet–Sedgewick's 2009 exposition of Smirnov words.

## Contents and build

- `note.tex`: complete proofs and references; no external figures or bibliography files.
- `note.pdf`: typeset note, supplied separately.
- `verify.py`: Python 3 checker using the standard library and exact integer arithmetic.
- `a185858-bfile.txt`: Hardin's 200-term table, from https://oeis.org/A185858/b185858.txt.
- `a185859-bfile.txt`: Hardin's width-four table, from https://oeis.org/A185859/b185859.txt.
- `verification.json`: finite-check results.
- `metadata.json`: title, creators, license, problem identifiers and coverage.

Build the note with Tectonic 0.17.0:

```sh
tectonic --untrusted note.tex
```

Alternatively run `pdflatex -interaction=nonstopmode -halt-on-error note.tex`
twice. The bibliography is embedded in the TeX source; BibTeX is unnecessary.
Reproduce the finite checks from the extracted directory:

```sh
python3 verify.py > verification.json
```

For width three, the checker enumerates all arrays for n=1,...,4 and uses
an independent row-extension count through n=200. For width four it enumerates
all arrays for n=1,...,3, compares ten states with five states, and uses an
independent actual-row extension count through n=200. It compares all 200
published terms of both sequences and checks both recurrence and
generating-function identities. The radical expression uses the exact
quadratic ring with square root of 13. It verifies the five-state
characteristic polynomial by the determinant expansion and its matrix
identity by exact multiplication. It also enumerates six small rectangular
cases and checks the used-cell description for 1<=n,k<=20.
All arithmetic is integral, with no rounding or numerical precision parameter.

## Mathematical coverage

The all-length formulas for both strip widths, rectangular divisibility,
transposition symmetry and fixed-width rationality have written proofs in
the note. The finite checks have the ranges reported in `verification.json`.
The specific higher-width empirical recurrences in A185860–A185863 and the
interior T(n,k) for n,k>=3 are not determined by the two small matrices.

The Lean declaration `D5.S3.Combinatorics.TraceArrays.HardinA185858.result`
proves the generating-function and positive-index radical formulas for
literal binary matrices and rational normalization by 128:
https://github.com/the-omega-institute/trureturing/blob/e072713035e715a2a3a08b13040b1d6e5e552731/D5/S3/Combinatorics/TraceArrays/HardinA185858.lean

The Lean declaration covers the width-three generating function and radical
formula. Its private supporting lemmas establish the width-three recurrence
and normalization. The rectangular and width-four corollaries are written
proofs, not additional claims of that declaration.

The mathematical sources are OEIS A185858, A185859 and A185866;
P. Flajolet and R. Sedgewick's *Analytic Combinatorics* (2009),
Example III.24, equation (70), https://algo.inria.fr/flajolet/Publications/book.pdf; and
R. P. Stanley's *Enumerative Combinatorics*, volume 1, second-edition
manuscript of 15 July 2011, section 4.7.1 (the weighted transfer-matrix method).
Exact source links and locators appear in the note.

## License

The note and accompanying checker are © 2026 Haobo Ma and Wenlin Zhang,
licensed CC BY 4.0: https://creativecommons.org/licenses/by/4.0/.
The supplied OEIS data retain their source attribution and the OEIS
CC BY-SA 4.0 license: https://oeis.org/wiki/The_OEIS_End-User_License_Agreement.
