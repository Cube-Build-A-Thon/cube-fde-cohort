# FAQ

**Does last week's work affect this week?**
Yes, in four ways.
1. *Code builds on code.* The MCP server you write in MB2 is used by the agent in MB4. The evals in MB6 run on your MB4 or MB5 system. The capstone reuses the same patterns.
2. *Everything shares the same data and ontology.* A mistake in how you read the data in MB1 can follow you into MB2, MB4 and MB5.
3. *Later steps depend on earlier ones.* Your trainer will tell you what must be passed before you join a capstone team.
4. *Skills carry forward.* The pull request flow and CI from the first weeks are used in every build after.

To keep one slow week from blocking the next, the course team releases fallback material (see "What if I missed a build?"). Do not wait for it: ask for help early.

**What if I missed a build, or mine did not pass?**
Tell your trainer. For builds that the next build depends on, the course team may release a reference version after the due date, in `reference/`. It is released after the deadline on purpose, so it cannot be used to solve the build it belongs to.

**Why can't I edit `data/` or `context/`?**
Everyone must work from the same data, or answers cannot be compared and checked. If you think something is wrong, open a `finding` issue with the file, the rows and what you found. If it is a real error, the course team publishes a new data version with a changelog entry, and you pull it in your next weekly update.

**What if the data changes after I hand in a build?**
A build is judged against the data version it was released with (see `data/CHANGELOG.md`). A correction does not make your earlier build wrong.

**Do I fork or use the template button?**
Fork. A fork stays linked to the official repository, so you can pull each week's new material. See [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md).

**Where do I put my code?**
In `builds/<build>/work/` for that build. Never inside `data/`, `context/` or the other read-only folders.

**My weekly update has a conflict. What now?**
You probably edited a read-only file. See the conflict table in [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md).

**Can I use Claude or Claude Code?**
Yes. You are still the author. If you cannot explain a line, you cannot hand it in. Course lessons teach each core mechanism by hand once before you use Claude Code for it.

**Who pays for Claude?**
Not decided yet. The course team will announce how students get access and any spending limit. Do not put your own card details or keys in this repository.

**Does this work on Windows?**
Not decided yet. The course team will announce whether native Windows or WSL is supported. The check in `checks/` runs with plain `python` on Windows.

**Who reviews my pull request?**
A classmate you are paired with reviews it, and the live trainer reviews it once. Add your reviewer as a collaborator on your fork first.

**Can I merge my own pull request?**
Only after your reviewer has approved it and CI is green (R5 in [`RULES.md`](RULES.md)).

**Can I open a pull request to the official repository?**
No. Use an issue. If you opened one by mistake, close it and open one in your fork.

**I committed a key. What do I do?**
Revoke it first, in the provider's dashboard. Then ask your trainer for help cleaning the history. Deleting the commit does not make the key safe.

**What counts as a finding?**
Two documents or files that disagree, a missing file you need, or data that cannot be right. Open a `finding` issue and write your assumption in `docs/decisions.md` while you wait.

**What is the difference between this repository and my capstone repository?**
This one holds your individual builds. Your team gets its own repository at capstone kickoff.
