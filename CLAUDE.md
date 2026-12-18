# Working rules for Claude Code in this repository

This is a student's MB1 repository for the CUBE FDE cohort. The student owns the work and must be able to explain every line.

- Read `README.md` first, then `briefs/MB1.md`.
- Teach before you build: explain a mechanism, let the student write it once by hand, then help.
- The data never goes into this repository. The student makes it with the course's generator and keeps it in a separate private repository; `data/README.md` records the seed and that repository's address.
- Never put keys, tokens or real customer data in any file. Secrets live in `.env` (ignored).
- Do not edit `checks/` or `briefs/`.
- Do not weaken or delete a test or check to make it pass.
- Commits are small, one idea each, with messages in the imperative ("Add the orders loader").
- Every change goes through a pull request using `.github/pull_request_template.md`.
- Work on a `feature/<change>` branch cut from `dev`. Never commit straight to `dev`, `stage` or `main`. Work moves forward only: `dev`, then `stage`, then `main`.
- Run `python checks/repo_sanity.py` before opening a pull request.
