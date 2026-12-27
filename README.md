# Overcrowding in the real hyperbolic Berezin process and the capacity of a real set in the Lie ball

Zhouding Liu · 27 December 2026 · AI-assisted preprint, without independent peer review.

[Manuscript](Crowding.pdf) · [LaTeX](Crowding.tex) · [Search metadata](result.json) · [Finite checks](check.py)

## Source and statement

Benjamini, Krauz and Paquette, Question 5.17. How fast does the overcrowding probability decay in a fixed compact set? The numbering follows the [longer preprint](https://arxiv.org/abs/2008.01063) associated with [Probability Theory and Related Fields 181 (2021), 197–209](https://doi.org/10.1007/s00440-021-01076-y).

The negative logarithm of the upper count tail has order n^(1+1/d) on any fixed compact set of positive volume. Changing the Berezin parameter costs at most O(n log n). With the Bernstein–Markov property the exact leading constant is 4π d/(d+1) times (d!/Cap(E,D))^(1/d). The maximum over centers in a radius R ball has an almost sure equivalent.

The exact constant uses [Bandtlow and Nivoche, JEMS 24 (2022), Theorem 1.1](https://doi.org/10.4171/JEMS/1148). This paper compares the holomorphic width with singular values on the real observation set. No sharp capacity constant is asserted for arbitrary irregular windows.

Run python3 check.py for finite diagnostics. They cannot verify the infinite statements. Run pdflatex twice on Crowding.tex to rebuild.
