# Install the image's Python packages with pip, not uv

**Archived:** 2026-12-01

**Part of:** github.com/billsix/runClaudeInContainer `tasks/archive/2026/12/01/replace-uv-with-pip-in-python-image-advice.md` (the decision and the new rule)

The image no longer uses uv. `entrypoint/03-install-python.sh` creates `/venv` with
`python3 -m venv` and installs `requirements.txt` with
`pip install --force-reinstall -c constraints.txt` (the venv has no
`--system-site-packages`, so the flag only keeps the install in line with the rule in
runClaudeInContainer `tasks/reference/python-coding-standard.md`). `make update-pins` writes
`constraints.txt` as a `pip freeze --all` (minus pip) of a clean venv built in the image.
`uv` left `entrypoint/01-install-base.sh` and its header comment. `constraints.txt` is
unchanged.

**Checked 2026-12-01 (nested):** `make image`, `make check` and `make format` exit 0, and `make format` changed nothing. `make
update-pins` produced the same package names as the committed lock; the committed file was
restored, so no version moved in this change. No CI workflow.
