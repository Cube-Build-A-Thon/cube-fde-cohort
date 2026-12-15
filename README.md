# cube-fde-cohort

The project repository for the CUBE Forward Deployed AI Engineer cohort. You work on one fictional client across the course: first as individual builds (MB1 to MB6), then as a team capstone.

**Status: skeleton.** Folders and the pull request template exist. Data, briefs and the starter ontology are released week by week and are not here yet.

## How to work

1. Fork this repository to your own GitHub account.
2. Clone your fork. Add this repository as `upstream` so you can pull new weeks:
   `git remote add upstream <URL of this repository>`
3. Each week: `git pull upstream main`.
4. Work on a branch in your fork. Open a pull request using the template. Each submission is a pull request with a README plus a 3 to 5 minute Loom, camera on, in your own voice.

## Where things are

| Folder | What is in it |
|---|---|
| `context/` | Information about the client and the project. Read it; do not edit it. |
| `data/` | Synthetic data. All of it is made up. |
| `builds/` | One folder per mini build. A build's brief appears on its release day. |
| `src/cube_fde/` | Small shared helpers only. |
| `checks/` | Checks you can run yourself. They test shape, not answers. |
| `docs/` | Your debt log and design decisions. |
| `capstone/` | The team template. Your team copies it out at capstone kickoff. |

## Rules

- All data here is synthetic. Do not add real customer data, keys or tokens. Secrets go in `.env`, which Git ignores.
- Every build has a prototype label and a debt log entry.
- A build you cannot explain does not pass.
