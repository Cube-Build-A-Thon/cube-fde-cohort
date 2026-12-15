# cube-fde-cohort: working rules for Claude Code

This is a student's fork of the CUBE FDE cohort project. The student owns the work and must be able to explain every line.

- Read `README.md` first, then the `BRIEF.md` of the build the student is on.
- Teach before you build: explain a mechanism, let the student write it once by hand, then help.
- Never put keys, tokens or real customer data in any file. Secrets live in `.env` (ignored by Git).
- All data under `data/` is synthetic.
- Do not edit `context/`. It is reference material.
- Every build ends with a pull request using `.github/pull_request_template.md`.
- Keep changes small and commits focused.
- Run `python checks/repo_sanity.py` before opening a pull request.
