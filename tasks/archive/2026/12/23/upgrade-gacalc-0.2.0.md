# Upgrade gacalc to 0.2.0, and look through the Python for what should change with it

**Completed:** 2026-12-23, on branch `upgrade-gacalc-0.2.0`

**Created:** 2026-12-23 (William Emerison Six <billsix@gmail.com>)

gacalc went from 0.1.1 to 0.2.0 in `requirements.txt` and `constraints.txt`; no other
package moved. The changes are in github.com/billsix/geometricalgebra `CHANGELOG.md`,
"[0.2.0]".

**What changed in the Python:** the ten games that build their model matrix from sympy
symbols now write `g3.G.from_real(_TX) * g3.Vector.e_1`, not `_TX * g3.Vector.e_1`. That
is gacalc's own spelling since `from_real` returns a `Scalar`: with it an editor or type
checker sees a `Vector`, where a bare sympy symbol in front makes it see a sympy `Expr`.
The matrix is the same, checked number for number.

**What needed no change:** `to_matrix` is called only on maps of vectors, so its new
`ValueError` cannot occur. Nothing here uses `from_real` on a graded type, `Odd_3`,
`symbolic_multivector`, the grade projections, the printed labels, or the comparisons
that now use a tolerance.

**Checks, in a new image:** all 15 modules import, the 11 tests pass, and
`entrypoint/format.sh` (ruff and ty) is clean. Not checked: playing a game on a real
display.
