# cube-fde-cohort

The project repository for the CUBE Forward Deployed AI Engineer cohort. You work on one fictional client across the course: first as individual builds (MB1 to MB6), then as a team capstone.

**New here? Read [`START-HERE.md`](START-HERE.md) first.** This README is the short overview; the rules and steps are in the guides.

**Status: skeleton.** The folders, the guides and the pull request template exist. The data, the briefs and the starter ontology are released week by week and are not here yet.

## Where things are

| Path | What is in it | Who edits it |
|---|---|---|
| `context/` | Information about the client and the project | Course team only |
| `data/` | Synthetic data, with a version and a changelog | Course team only |
| `builds/<build>/BRIEF.md`, `starter/` | The brief and starting files for a build | Course team only |
| `builds/<build>/README.md`, `work/` | Your submission for that build | You |
| `src/cube_fde/` | Small shared helpers | Course team only |
| `checks/` | Checks you can run yourself. They test shape, not answers | Course team only |
| `docs/` | `decisions.md` and `debt-log.md` | You |
| `reference/` | Fallback material released after a build's due date | Course team only |
| `capstone/` | The team template, copied out at capstone kickoff | Course team, then your team |

## Guides

| File | Read it for |
|---|---|
| [`START-HERE.md`](START-HERE.md) | What this is and what your job is |
| [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md) | Fork, weekly update, branches, pull requests, review, conflicts |
| [`RULES.md`](RULES.md) | The numbered rules and how each is checked |
| [`SUBMISSION-GUIDE.md`](SUBMISSION-GUIDE.md) | What to hand in, and the checklist |
| [`FAQ.md`](FAQ.md) | Common questions |
| [`docs/decisions.md`](docs/decisions.md) | How to record a design decision |

## Environment variables

Copy `.env.example` to `.env`. Never commit `.env`.

| Variable | Purpose |
|---|---|
| `ANTHROPIC_API_KEY` | Your Claude API key, once the course tells you how to get one |
