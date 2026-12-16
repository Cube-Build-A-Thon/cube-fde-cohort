# GitHub guide

How to work in your fork, week by week.

```text
Official repository  (Cube-Build-A-Thon/cube-fde-cohort)      <- upstream, course team only
        │  fork
        ▼
Your fork            (your-username/cube-fde-cohort)         <- your branches and pull requests
```

## 0. One-time setup

You need `git`, Python 3.11 or newer, and a GitHub account. Course lesson P4 covers installation.

```sh
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"     # the email on your GitHub account
ssh -T git@github.com                                # or sign in with: gh auth login
```

## 1. Fork and clone

1. On the official repository page, click **Fork**. Fork it to your own account, not to an organization.
2. Clone your fork and add the official repository as `upstream`:

```sh
git clone https://github.com/<your-username>/cube-fde-cohort.git
cd cube-fde-cohort
git remote add upstream https://github.com/Cube-Build-A-Thon/cube-fde-cohort.git
git remote -v                          # origin = your fork, upstream = the official repo
python checks/repo_sanity.py           # should print PASS
```

3. Copy `.env.example` to `.env` and fill it in.

## 2. Every week: update your fork

New briefs, data and fixes arrive in the official repository. Bring them into your fork before you start a build:

```sh
git switch main
git fetch upstream
git merge upstream/main
git push origin main
```

You can also click **Sync fork** on your fork's page on GitHub, then `git pull` locally.

Because you only edit your own files (see "Who works where"), this merge should not conflict. If it does, stop and read section 6.

## 3. Who works where

| Path | Who | Notes |
|---|---|---|
| `builds/<build>/README.md`, `builds/<build>/work/` | You | This is your submission |
| `docs/decisions.md`, `docs/debt-log.md` | You | Add to them; do not rewrite other people's rows |
| `.env` | You | Never committed |
| `context/`, `data/`, `checks/`, `reference/`, `src/cube_fde/` | Course team | Read only. Report problems as a `finding` issue |
| `builds/<build>/BRIEF.md`, `builds/<build>/starter/` | Course team | Read only. Copy a starter file into `work/` to change it |

Keeping your files and the course team's files in different places is what keeps the weekly update free of conflicts.

## 4. Branch, commit, pull request

One branch per build:

```sh
git switch main
git switch -c mb1-seller-analysis
# ...work in builds/mb1-seller-analysis/work/ ...
python checks/repo_sanity.py
git add builds/mb1-seller-analysis docs
git commit -m "Reconcile order revenue to settlements and list the gap by cause"
git push -u origin mb1-seller-analysis
```

Open the pull request on GitHub, or with `gh`:

```sh
gh pr create --repo <your-username>/cube-fde-cohort --base main --fill
```

**Check the base repository.** On the "Open a pull request" page, the left side must say `<your-username>/cube-fde-cohort`, base `main`. GitHub defaults to the official repository. A pull request there is a mistake (R1, R4). Close it and open it again in your fork.

Good and bad commit messages:

```text
Good                                                   Avoid
Reconcile order revenue to settlements                 update
Document duplicate order_items found in MB1 data       fix
Add unit test for the tool's pagination error          final / final2
```

## 5. Review

1. Add your reviewer as a collaborator on your fork (Settings, Collaborators).
2. Ask for their review on the pull request.
3. When you review someone else's pull request: read the README, run what it says to run, and leave at least two comments that say what to change and why.
4. Merge only after the review and with CI green. Use **Squash and merge**, then delete the branch.

On the free GitHub plan, nothing forces a review before merge. It is a convention that your trainer checks in the pull request history.

## 6. Conflicts

If the weekly update or a merge reports a conflict:

```sh
git status                      # which files
```

| Conflict in | What to do |
|---|---|
| Your own `builds/<build>/work/` or `README.md` | You own it. Open the file, find `<<<<<<<`, `=======`, `>>>>>>>`, keep what is right (often both), remove the markers, run the check, then `git add` and `git commit`. |
| `docs/decisions.md` or `docs/debt-log.md` | Keep both sides and put them in order. |
| `context/`, `data/`, `checks/`, `BRIEF.md`, `starter/` | You edited something that is read only. Undo your edit (`git checkout upstream/main -- <path>`) and ask. |

Stuck? `git merge --abort` puts you back where you started with nothing lost.

## 7. Common problems

| Symptom | Fix |
|---|---|
| `Permission denied` or `Repository not found` | Wrong GitHub account, or you cloned the official repository instead of your fork. Check `git remote -v`. |
| `rejected ... (fetch first)` | `git pull --rebase origin <your-branch>`, resolve, push. |
| I opened a pull request in the official repository | Close it and open one in your fork. Do not delete anything. |
| I pushed to `main` by mistake | Do not force-push. `git revert <sha>`, push, and tell your trainer. |
| CI says "Committed env file" or "Possible secret" | Remove it and **revoke the credential now**. Deleting the commit does not make it safe. |
| A file in `data/` or a brief looks wrong | Open a `finding` issue on the official repository. Do not edit it. |

## Never commit secrets

API keys, tokens, passwords, `.env` files, private credentials, real customer data. Use `.env` for values and `.env.example` for names.
