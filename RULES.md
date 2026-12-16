# Rules

These are the rules for your fork and your submissions. The last column says how each one is checked. Rules marked "Convention" are not enforced by GitHub on a free plan, but they are still assessed through your pull request history.

## 1. Repository rules

| # | Rule | Checked by |
|---|---|---|
| R1 | Work in your own fork. Your fork is your submission repository. Do not open pull requests against the upstream repository. Use an issue for a question or a correction. | Review |
| R2 | `main` in your fork is the upstream `main` plus your merged builds. Work on branches. Do not force-push to `main`. Do not rewrite merged history. | History |
| R3 | Do not edit `context/`, `data/`, `checks/`, `reference/`, `src/cube_fde/`, or any `BRIEF.md` or `starter/` folder. If something there looks wrong, open a `finding` issue. | CI manifest check, review |
| R4 | Open each pull request against **your own fork's** `main`. Check the "base repository" dropdown: GitHub picks the upstream repository by default. One build is one pull request. | Reviewer |
| R5 | Do not merge your own pull request unreviewed. The reviewer must have read it and run it. CI must be green before you merge. | Convention |
| R6 | Small commits with messages that say what changed and why. `update`, `fix` and `final` are not messages. | Review |
| R7 | Do not delete or weaken a check to turn CI green. Fix the cause, or explain the change in `docs/decisions.md`. | Review |

## 2. What every build needs

| # | Rule | Checked by |
|---|---|---|
| R8 | Each build is handed in as one pull request with all of: a `README.md` in the build folder (what it does, how to run it, one design decision, the prototype label, the question it tests, the debt log), an entry in `docs/decisions.md`, a row in `docs/debt-log.md`, and a 3 to 5 minute Loom link: camera on, your own voice. | Trainer |
| R9 | A build you cannot explain does not pass. You must be able to say why each line is there, what breaks it, and how you tested it. | Walkthrough, Loom |
| R10 | Allowed tools: any editor, any library you can name and justify, and AI assistants such as Claude Code. You are accountable for everything you commit. | Walkthrough |

## 3. Honesty rules

- **Say what you built, not what it sounds like.** A stub is labelled a stub. A prototype is labelled a prototype.
- **Real results only.** Terminal output, numbers and screenshots in your pull request come from commands you ran. Do not type output by hand.
- **"It works" is not a result.** Say what you ran, on what data, and what it printed.
- **Contradictions are findings.** If the brief, the data or a lesson disagree, open a `finding` issue and write your assumption in `docs/decisions.md`. Do not silently pick a side.
- **Log your shortcuts.** Every build has an honest debt log entry.

## 4. Data and secrets rules

| # | Rule | Checked by |
|---|---|---|
| R11 | All data in this repository is synthetic. Do not add real customer, employer or personal data, ever. | Review |
| R12 | No secrets in the repository or its history: no keys, tokens, passwords or `.env` files. Put names in `.env.example` and values in `.env`, which Git ignores. | CI secret scan |
| R13 | If a secret gets committed, **revoke it first**, then ask for help cleaning the history. Deleting the file or the commit does not make an exposed key safe. | Trainer |
| R14 | Do not paste keys or private data into prompts, issues, pull requests, screenshots or your Loom. Check your terminal and browser tabs before you record. | Review |
| R15 | Keep the repository light. No file over 50 MB (GitHub warns at that size), no model downloads, no data exports, no `.duckdb` files. | Review |

## 5. Review rules

- Your fork is public. Add your assigned reviewer as a collaborator (Settings, then Collaborators) before you ask for review.
- When you review, leave at least two comments that say what to change and why. Do not approve what you did not read or run.
- Be specific and kind. Say what is good as well as what is wrong.

## 6. Deadlines

- A build is due at 11:59 PM ET on the date in its brief.
- If you are late or you hand in something unfinished, say so in the pull request. Ask for help before the deadline, not after.

## 7. Team capstone

Your team gets its own repository at capstone kickoff. The rules above still apply, plus the team rules in `capstone/README.md` once they are released.
