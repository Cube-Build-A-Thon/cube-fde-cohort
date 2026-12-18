# FAQ

**Does last week's work affect this week?**
Yes, in four ways.
1. *Code builds on code.* The MCP server you write in MB2 is used by the agent in MB4. The evals in MB6 run on your MB4 or MB5 system.
2. *Everything shares the same data.* A mistake in how you read the data in MB1 can follow you into MB2, MB4 and MB5.
3. *Later steps depend on earlier ones.* Your trainer will tell you what must be passed before you join a capstone team.
4. *Skills carry forward.* The pull request flow and CI from the first weeks are used in every build after.

**What if I missed a build, or mine did not pass?**
Tell your trainer early. For builds the next one depends on, the course team may share a reference version after the due date. It comes after the deadline on purpose, so it cannot be used to solve the build it belongs to.

**Why is the data not in my repository?**
The data never goes into this repository: it keeps the repository light, and it is how you would handle a client's data. You make your own data with the course's generator and your own seed, and push it to a separate private repository that holds only your data. Your seed and that repository's address go in `data/README.md`.

**Will my data match a classmate's?**
No. Each student uses their own seed, so the data and the answers differ. The same seed always gives the same files, so the course team can regenerate yours.

**What if the generator changes after I hand in a build?**
A build is judged on the data your seed made when you handed it in. A fix to the generator does not make your earlier build wrong.

**Do I fork or use the template?**
Use the template: **Use this template**, then **Create a new repository**. Do not fork it. See [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md).

**Why `dev`, `stage` and `main` when my repository is small?**
Because a client repository works this way, and S03 has you practise it: `main` is production and always deployable, `stage` is the release candidate under test, `dev` takes finished features, and each change is a short-lived `feature/` branch. You open pull requests into `dev` and promote forward, never backwards.

**My repository has no `dev` branch.**
You did not tick "Include all branches" when you used the template. Run `git branch stage`, `git branch dev` and `git push -u origin stage dev`, then set the default branch to `dev` in Settings, Branches. See [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md).

**Can my repository be private?**
Private is the default. Add the course team (`Cube-Buildathon`) and your review partner as collaborators (Settings, Collaborators). GitHub on a free plan does not enforce branch rules on a private repository, so you hold yourself to them.

**Can I use Claude or Claude Code?**
Yes. You are still the author. If you cannot explain a line, you cannot hand it in. Lessons teach each core mechanism by hand once before you use Claude Code for it.

**Who pays for Claude?**
You pay for your own model usage. The course does not fund keys or credits. Set a spend limit on your key before the first call, and use Haiku while developing (lesson P3). For MB1, MB3, MB5 and MB6 you may use any provider, including free ones; trainer and Veda support covers Claude only. Never put card details or keys in this repository.

**Does this work on Windows?**
Not decided yet. The course team will announce whether native Windows or WSL is supported. The check runs with plain `python` on Windows.

**Who reviews my pull request?**
A classmate. You share your pull request with them, they review it, and it is merged once they approve. Nothing goes to a trainer.

**Can I merge my own pull request?**
Only after your reviewer has approved it and CI is green (R5 in [`RULES.md`](RULES.md)).

**I committed a key. What do I do?**
Revoke it first, in the provider's dashboard. Then ask the course team for help cleaning the history. Deleting the commit does not make it safe.

**What counts as a finding?**
Two documents or files that disagree, a missing file you need, or data that cannot be right. Open a `finding` issue on the course repository and write your assumption in `docs/decisions.md` while you wait.

**What about the capstone?**
Your team gets its own repository at capstone kickoff. This repository holds your individual builds.
