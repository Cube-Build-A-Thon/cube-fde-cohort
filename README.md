# cube-fde-cohort

The starting repository for the CUBE Forward Deployed AI Engineer cohort. You create your own MB1 repository from it, then keep building in that repository: the six mini builds (MB1 to MB6) build on each other, and the briefs arrive one at a time.

**New here? Read [`START-HERE.md`](START-HERE.md) first.**

**Client scenario (MB1):** the seller's founder says "we sell more every month but have less cash." Find out why.

## Where things are

| Path | What is in it |
|---|---|
| `briefs/` | The brief for each build, released when the build starts |
| `mb1/` | Your MB1 work. `README.md` has the headings you must keep |
| `data/` | `README.md` only. You generate your data with the course's generator (`cube-fde-cohort-data`), keep it in a separate private repository, and record the seed, the generator version and that repository here. Data is never committed |
| `checks/` | The check CI runs. Shape only; it does not grade your answers |
| `docs/` | Your `decisions.md` and `debt-log.md` |
| `.github/` | The pull request template, issue templates and CI |

## Guides

| File | Read it for |
|---|---|
| [`START-HERE.md`](START-HERE.md) | What this is and what your job is |
| [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md) | Create your repo, branch, pull request, review, conflicts |
| [`RULES.md`](RULES.md) | The numbered rules and how each is checked |
| [`SUBMISSION-GUIDE.md`](SUBMISSION-GUIDE.md) | What to hand in for each build |
| [`FAQ.md`](FAQ.md) | Common questions |

## Environment variables

Copy `.env.example` to `.env`. Never commit `.env`.

| Variable | Purpose |
|---|---|
| `ANTHROPIC_API_KEY` | Your Claude API key, once the course tells you how to get one |
