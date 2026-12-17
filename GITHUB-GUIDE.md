# GitHub guide

How to work in your repository.

```text
Course template  (Cube-Build-A-Thon/cube-fde-cohort)     <- read only for you
        │  "Use this template" (do not fork)
        ▼
Your repository  (your-username/your-repo)               <- your branches and pull requests
```

## 0. One-time setup

You need `git`, Python 3.11 or newer, and a GitHub account (course lesson P4).

```sh
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"     # the email on your GitHub account
ssh -T git@github.com                                # or sign in with: gh auth login
```

## 1. Create your repository

1. On the course repository page, click **Use this template**, then **Create a new repository**.
2. Owner: your own account. Name: for example `fde-cube`. Visibility: **Private**. Then add the course team as a collaborator (step 5 below). On a free plan GitHub does not enforce branch rules on a private repository, so reviewing before you merge is a habit you keep yourself.
3. Clone it and run the check:

```sh
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
python checks/repo_sanity.py           # should print PASS
```

4. Copy `.env.example` to `.env` and fill it in.
5. Add the course team as a collaborator: your repository's **Settings**, then **Collaborators**, then **Add people**, and enter `Cube-Buildathon`. Do the same for your data repository when you make it.
6. If your trainer asks for it, turn on Actions: your repository's **Actions** tab, then enable workflows. CI runs on your pull requests.

## 2. Make your data

You make your own synthetic data with the course's generator and your own seed. Push the generated files to a **separate private repository** that holds only your data, and share it with your reviewer. This repository never holds data: `.gitignore` and CI keep it out. Record your seed and the data repository's address in `data/README.md`. Steps are in `data/README.md`.

## 3. Branch, commit, pull request

One branch per change:

```sh
git switch main
git switch -c mb1-load-orders
# ...work...
git status                          # what changed?
git diff --staged                   # exactly what you are about to commit
git commit -m "Add the orders loader"
git push -u origin mb1-load-orders
```

Open the pull request on GitHub, or with `gh pr create --fill`. It goes into your own `main`. Fill in every part of the template: What, Why, How tested, Risk.

Commit messages:

```text
Good                                         Avoid
Add the orders loader                        update
Document duplicate order ids in orders       fix
Reconcile revenue to settlements by month    final / final2
```

Use the imperative ("Add"), keep the first line short, and put one idea in each commit.

## 4. Review

1. Add your reviewer as a collaborator (Settings, Collaborators). Add them to your data repository too. Your review partner invites you to their repository the same way, so you can review theirs.
2. Share your pull request with them and ask for a review. Nothing goes to a trainer.
3. When you review: read every line, run what the README says, and leave at least two comments that say what to change and why.
4. Merge only after the review and with CI green. Use **Squash and merge**, then delete the branch.

On a free GitHub plan nothing forces a review before merge. It is a convention: merge once your reviewer approves.

## 5. Check your work before you ask for review

The lesson S03 check reads your branch and your pull request description. Save the description in a text file outside the repository (here `pr.md`, one folder up), then run this from the root of your repository:

```sh
python checks/s03_check.py . --pr ../pr.md
```

## 6. Getting course updates

Your repository has no link to the template, so updates do not arrive on their own. When the course team publishes a fix or a new brief, the announcement says what changed. For briefs you only need to copy the new file. Your own work lives in `mb1/`, `docs/` and `data/README.md`; the course does not overwrite those. If the course team says to merge template changes:

```sh
git remote add template https://github.com/Cube-Build-A-Thon/cube-fde-cohort.git
git fetch template
git merge template/main --allow-unrelated-histories
```

Resolve any conflict with section 7 and ask if unsure.

The first time you do this, Git sees two repos with no shared history, so every file that the course changed since you created your repo shows as a conflict. This is normal. For course files you did not edit (guides, `.github/`, `checks/`), keep the template's version: `git checkout --theirs <file>`. For files you did edit, keep both sides (section 7). Then `git add` and `git commit`. After this first merge, later updates are ordinary merges and conflict only where you and the course both changed the same lines.

## 7. Conflicts

```sh
git status                          # which files
```

| Conflict in | What to do |
|---|---|
| Your own files | Open the file, find `<<<<<<<`, `=======`, `>>>>>>>`, keep what is right (often both), remove the markers, run the check, `git add`, `git commit`. |
| `docs/decisions.md` or `docs/debt-log.md` | Keep both sides and put them in order. |
| `checks/` or `briefs/` | Take the template's version: `git checkout template/main -- <path>`. |

Stuck? `git merge --abort` puts you back where you started with nothing lost.

## 8. Common problems

| Symptom | Fix |
|---|---|
| `Permission denied` or `Repository not found` | Wrong GitHub account, or you cloned the course template instead of your own repository. Check `git remote -v`. |
| `rejected ... (fetch first)` | `git pull --rebase origin <your-branch>`, resolve, push. |
| I pushed to `main` by mistake | Do not force-push. `git revert <sha>`, push, and tell your trainer. |
| CI says "tracked data file" | `git rm --cached <file>`; the data must stay out of Git. If it was already pushed, tell your trainer. |
| CI says "Committed env file" or "Possible secret" | Remove it and **revoke the credential now**. Deleting the commit does not make it safe. |
| The generated data or a brief looks wrong | Open a `finding` issue on the course repository. Do not edit it. |

## Never commit secrets

API keys, tokens, passwords, `.env` files, private credentials, real customer data. Use `.env` for values and `.env.example` for names.
