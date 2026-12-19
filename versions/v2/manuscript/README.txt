The second fold count on doubled triangles
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build note.tex with Tectonic 0.17.0 using
    tectonic --untrusted note.tex
or run pdflatex note.tex twice. The bibliography is inline.

Theorem 1 identifies the two lowest fold counts and the colorings
attaining them. The Lean declaration linked in the text proves the
equivalence at the minimum. The further results have written proofs.

Run python3 check.py with standard Python 3.9 or later, assertions enabled.
The program enumerates every labeled coloring for n = 1, 2, 3. It tests
the vertex congruences and counts folds on distinct physical edges.
It compares the colorings with a boundary ring having two changes
against all strip words, including their predicted fold counts. It also
checks parity, the minimizers, the six corner swaps and the least count
outside the strip family when n >= 2. The columns give n, the number of
good colorings, the number in the strip family and the histogram
(fold count, frequency) over all good colorings.
