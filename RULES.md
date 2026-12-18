# Rules

The last column says how each rule is checked. "Convention" means GitHub does not force it on a free plan, but your reviewer still checks your pull request history.

## 1. Repository rules

| # | Rule | Checked by |
|---|---|---|
| R1 | Your repository is yours: create it from the template, and do all your work in it. Do not push to the course template. Report problems with an issue on the course repository. | Review |
| R2 | Work on branches. One branch is one change, named `feature/<change>` and cut from `dev`, merged by pull request. Work moves forward only: `dev`, then `stage`, then `main`, each by pull request. Do not commit straight to `dev`, `stage` or `main`. Do not force-push them. Do not rewrite merged history. A hotfix is cut from `main` and merged back to `stage` and `dev`. | History, S03 check (names and the ladder), convention |
| R3 | Do not edit `checks/` or `briefs/`. If something there looks wrong, open a `finding` issue. | Review |
| R4 | One build is one pull request. The pull request uses `.github/pull_request_template.md` with What, Why, How tested and Risk filled in. | S03 check, reviewer |
| R5 | Do not merge your own pull request unreviewed. The reviewer must have read it and run it. CI must be green before you merge. | Convention |
| R6 | Small commits, one idea each, messages in the imperative: "Add the orders loader", not "Added" or "update". | S03 check, review |
| R7 | Do not delete or weaken a check to turn CI green. Fix the cause, or explain the change in `docs/decisions.md`. | Review |

## 2. What every build needs

| # | Rule | Checked by |
|---|---|---|
| R8 | Each build is one pull request with: the build's `README.md` (what it does, how to run it, results, one design decision, prototype label, the question it tests, debt log), an entry in `docs/decisions.md`, a row in `docs/debt-log.md`, and a 3 to 5 minute Loom link: camera on, your own voice. | Trainer |
| R9 | A build you cannot explain does not pass. You must be able to say why each line is there, what breaks it and how you tested it. | Walkthrough, Loom |
| R10 | Any editor, any library you can name and justify, and AI assistants such as Claude Code are allowed. You are accountable for everything you commit. | Walkthrough |

## 3. Honesty rules

- **Say what you built, not what it sounds like.** A prototype is labelled a prototype.
- **Real results only.** Terminal output, numbers and screenshots come from commands you ran. Do not type output by hand.
- **"It works" is not a result.** Say what you ran, on what data and what it printed.
- **Contradictions are findings.** If the brief, the data or a lesson disagree, open a `finding` issue and write your assumption in `docs/decisions.md`.
- **Log your shortcuts** in the debt log.

## 4. Data and secrets rules

| # | Rule | Checked by |
|---|---|---|
| R11 | The data never goes into this repository. Make it with the course's generator and push it to a separate private repository that holds only your data, shared with the people who can see this one. Record your seed and that repository's address in `data/README.md`. No data files, exports or `.duckdb` files in a commit. | CI check, S03 check |
| R12 | All data is synthetic. Do not add real customer, employer or personal data, ever. | Review |
| R13 | No secrets in the repository or its history: no keys, tokens, passwords or `.env` files. Names go in `.env.example`, values in `.env`. | CI secret scan |
| R14 | If a secret is committed, **revoke it first**, then ask for help cleaning the history. Deleting the file or the commit does not make it safe. | Trainer |
| R15 | Do not paste keys or private data into prompts, issues, pull requests, screenshots or your Loom. Check your terminal and tabs before you record. | Review |

## 5. Review rules

- A lab is handed in as a pull request into `dev` in your repository, with a README. You share it with a classmate. They review it, and it is merged once they approve. Promotions into `stage` and `main` are reviewed the same way. Nothing goes to a trainer. A Loom is only for builds.
- Your repository is private. Add the course team (`Cube-Buildathon`) and your reviewer as collaborators (Settings, then Collaborators) before you ask for review.
- When you review, leave at least two comments that say what to change and why. Mark small, optional points with "Nit:". Do not approve what you did not read or run.
- Be specific and kind. Say what is good as well as what is wrong.

## 6. Deadlines

- A build is due at 11:59 PM ET on the date in its brief.
- If you are late or hand in something unfinished, say so in the pull request. Ask for help before the deadline, not after.
