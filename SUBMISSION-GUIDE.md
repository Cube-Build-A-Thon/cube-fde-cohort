# Submission guide

What you hand in for each build. One build is one pull request in your own repository.

## The checklist

Copy this into your pull request and tick each line honestly.

```text
[ ] The pull request is in MY repository, from a branch named for the change
[ ] Description has What, Why, How tested, Risk, each filled in
[ ] At least two commits, each one idea, messages in the imperative
[ ] The build's README has all its headings filled in (what, how to run, results,
    one design decision, prototype label, the question it tests, debt log, Loom)
[ ] How to run it works on a fresh clone (I tried it)
[ ] Every number in the README came from a command I ran, and the command is written next to it
[ ] docs/decisions.md has an entry for my design decision
[ ] docs/debt-log.md has a row for each shortcut
[ ] python checks/repo_sanity.py prints PASS
[ ] No secrets, .env files, data files or .duckdb files in any commit
[ ] I did not edit checks/ or briefs/
[ ] Loom link is in the pull request: 3 to 5 minutes, camera on, my own voice
[ ] My reviewer has read it, run it, and approved
```

## What you hand in

| # | Item | What it must be |
|---|---|---|
| 1 | Pull request | In your repository, one build, template filled in |
| 2 | Build README | `mb1/README.md` (and `mb2/`, ... later), with the headings kept |
| 3 | Your work | In the build's folder: queries, code, documents the brief asks for |
| 4 | Decision entry | One entry in `docs/decisions.md` |
| 5 | Debt log | Rows in `docs/debt-log.md` |
| 6 | Loom | Link in the pull request, watchable without signing in |

A lab is handed in as a pull request with a README. You share the pull request with a classmate, they review it, and it is merged once they approve. Nothing goes to a trainer, and a Loom is only for builds. How a build is handed in for marking is announced by the course team.

## The prototype label

Use one of:

- **Throwaway prototype:** built to learn something; not meant to be kept.
- **Keeper prototype:** works for its question; would need more work to ship.
- **Production candidate:** tested, logged and safe enough to put in front of a client.

Say why in one sentence.

## The question it tests

Each build answers one question. Write it in your own words, then say what you found and how you know.

## The debt log

A shortcut you took, why, and what it will cost later. An honest debt log is a good sign. An empty one is not believed.

## Check from a fresh clone

```sh
cd ..
git clone https://github.com/<you>/<your-repo>.git check-copy
cd check-copy
git switch <your-branch>
# follow your own README, word for word
```

If a step fails, fix the README or the code, not the check.

## Late or unfinished work

Say so at the top of the pull request: what is missing and why. Ask for help before the due date if you are blocked.

## The Loom

3 to 5 minutes, camera on, your own voice. Teach the concept the brief names, then walk through your code. Show real commands running. Do not show keys, `.env` or private tabs. Be ready to be asked about anything you showed.

## After you submit

Your reviewer reads and runs it. You may be asked to explain a line. Keep the branch until the build is accepted.
