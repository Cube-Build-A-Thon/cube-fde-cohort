# Submission guide

Exactly what you hand in for each build. One build is one pull request in your own fork.

## The checklist

Copy this into your pull request and tick each line honestly.

```text
[ ] Pull request is in MY fork (base repository: <me>/cube-fde-cohort, base branch: main)
[ ] Branch is named for the build (for example mb1-seller-analysis)
[ ] builds/<build>/README.md has: what it does, how to run it, one design decision,
    the prototype label, the question it tests, the debt log
[ ] How to run it works on a fresh clone (I tried it)
[ ] Every number in the README came from a command I ran, and the command is written next to it
[ ] docs/decisions.md has an entry for my design decision
[ ] docs/debt-log.md has a row for each shortcut
[ ] python checks/repo_sanity.py prints PASS
[ ] No secrets, .env files, exports or .duckdb files in the pull request
[ ] I did not edit context/, data/, checks/, reference/, BRIEF.md or starter/
[ ] Loom link is in the pull request: 3 to 5 minutes, camera on, my own voice, covers what the brief says it must teach
[ ] My reviewer has been added as a collaborator and has approved
```

## What you hand in

| # | Item | What it must be |
|---|---|---|
| 1 | Pull request | In your fork, one build, filled-in template |
| 2 | Build README | In `builds/<build>/README.md`, with the six parts above |
| 3 | Your work | In `builds/<build>/work/`: code, queries, documents the brief asks for |
| 4 | Decision entry | One entry in `docs/decisions.md`, using its template |
| 5 | Debt log | Rows in `docs/debt-log.md` |
| 6 | Loom | Link in the pull request. Anyone with the link can watch it without signing in |

## The prototype label

Every build says what kind of thing it is, so nobody mistakes it for something it is not. Use one of:

- **Throwaway prototype:** built to learn something; not meant to be kept.
- **Keeper prototype:** works for its question, would need more work to ship.
- **Production candidate:** tested, logged and safe enough to put in front of a client.

Say why you chose that label in one sentence.

## The question it tests

Each build exists to answer one question, such as "can Claude answer ops questions using only these tools?". Write the question in your own words, then say what answer you found and how you know.

## The debt log

A shortcut you took, why you took it, and what it will cost later. An honest debt log is a good sign. An empty one is not believed.

## Check from a fresh clone

Before you ask for review, prove your instructions work for someone else:

```sh
cd ..                                              # leave your working copy
git clone https://github.com/<you>/cube-fde-cohort.git check-copy
cd check-copy
git switch <your-branch>
# now follow your own README, word for word
```

If a step does not work, fix the README or the code, not the check.

## Late or unfinished work

Say so at the top of the pull request: what is missing and why. Do not hide it. Ask for help before the due date if you are blocked.

## The Loom

- 3 to 5 minutes. Camera on. Your own voice.
- Teach the concept the brief names, then walk through your code.
- Show real commands running. Do not show keys, tokens, `.env` or private tabs.
- Be ready to be asked about anything you showed.

## After you submit

The live trainer reviews it once. You may be asked to explain a line of your code. Keep the branch until the build is accepted.
