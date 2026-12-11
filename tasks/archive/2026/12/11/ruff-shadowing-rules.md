# Turn on ruff's shadowing rules

**Created and completed:** 2026-12-11 (William Emerison Six <billsix@gmail.com> decided
the rule; the agent applied it in the overnight batch on branch `ruff-shadowing-rules`).
**Source:** github.com/billsix/runClaudeInContainer
`tasks/archive/2026/12/11/python-error-on-shadowed-names.md` (the rule, "Shadowing a
builtin is an error" in its `tasks/reference/python-coding-standard.md`, and the sweep
of every Python project of the maintainer's).

## What was done

`pyproject.toml`'s ruff lint `extend-select` gained `A001`, `A002`, `A005`, `PLR1704`,
`PLW2901` and `F402`. The 13 findings, all builtin names in the games, were renamed
inside their function only, by an AST-scoped script
(`tasks/adhoc/ruff-shadowing-rules/rename_in_function.py`, removed at archive; in git
history): `dir` → `direction` (bunner `handle_input`, myriapod's direction local,
`inverse_direction`, `is_horizontal`, kinetix's ball constructor and `collide`), `type`
→ `kind` (avenger's `Enemy`, eggzy's enemy constructor, leadingedge's
`add_to_draw_list`), `powerup` (kinetix's comprehension), `new_type` (kinetix
`change_type`) and `draw_kind` (leadingedge's profiler loop), and `id` → `label`
(leadingedge `draw_points`). Attributes such as `self.dir` and `self.type` were left
alone. The two keyword call sites, `Enemy(type=...)` in avenger, became `kind=`.

## Verification

`make format` (ruff, ruff format, ty) and `make check` (every game imports, 11 tests)
passed in the `codetheclassics` image. The pixel and trace identity gate
(`tools/ctc_gate_all.sh`) was not run: the renames are local names and two keyword
arguments, which ty checks.
