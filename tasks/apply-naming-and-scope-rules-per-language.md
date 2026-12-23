# Apply the naming and scope rules, per language (Python, bash)

**Completed:** 2026-12-23 (William Emerison Six <billsix@gmail.com>), by the agent in an
overnight batch. Created 2026-11-25 as one of the per-repository tasks of
github.com/billsix/towersofhanoi
`tasks/apply-naming-and-scope-rules-per-language-across-repositories.md`.

## The rules

Five naming and scope rules, written per language in the coding standards of
github.com/billsix/runClaudeInContainer `tasks/reference/` (`python-coding-standard.md`,
"Inline a value used once" and "What earns an extraction"; `shell-and-gate-scripts.md`,
"Names and scope in bash").

## Scope

Swept: `pgzero_gl/`, `tools/` and `tests/`. The 11 game files under `vol1/` and `vol2/`
were left out, a decision made by the agent at its discretion: their game logic is Eben
Upton's published code, kept behaviour-faithful so that it can be read beside the book,
and their engine sections are kept identical across the games on purpose
(`tasks/reference/code-the-classics-tightening.md`). `entrypoint/*.sh` was done in the
fleet pass of 2026-11-26.

## What changed

- `pgzero_gl/audio.py`: `_Voice.start_fadeout` inlined `frames`; `_Engine._mix_voice`
  inlined the slice `sl`; `Music._stream` dropped `outer`, an alias of `self` that its
  nested generator can close over.
- `tools/check_imports.py`: `import_module_from_path` moved inside `main`, its only
  caller, and its `relative` was inlined.
- `tools/ctc_verify_game.sh`: `other`, read once to set `baseline`, was inlined.

## What was left alone

- **Python:** `gl.compile_shader` (one caller, but the reference doc lists it in the
  package's interface); `_mixer`'s `voices` (a snapshot taken under the lock); values of
  several lines (`decoded`, `inner`, `is_dataclass`); `ctc_capture_frame.py`'s `data` (a
  framebuffer read, made for its effect); `check_imports.py`'s `module` and `pattern`,
  which name what they hold; the tests' inputs.
- **bash:** `xvfb=$!` and `start=$SECONDS` are read before their source changes; the
  other two leads were per-command `PYTHONPATH=` assignments, not variables.

## Verification

In the existing `codetheclassics` image: ruff and `ty` clean; `tools/check_imports.py`
15 of 15; pytest 11 passed; `tools/run_games_xvfb.sh` ran all 11 games. The old and new
mixers gave identical samples for the same voices, fades and loops, and the music
generator the same sequence. `tools/ctc_verify_game.sh --against` compared `boing.py`
with `boing_gl1.py` (pixel-identical) and still rejected a file from another folder;
shellcheck reported the same four findings before and after. Sound was not heard:
play-testing audio is the maintainer's.
