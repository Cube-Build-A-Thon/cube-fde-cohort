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
The data never goes into Git: it keeps the repository light, and it is how you would handle a client's data. Run `python scripts/fetch_data.py` to get it. The script checks that your files are identical to everyone else's.

**What if the data changes after I hand in a build?**
A build is judged against the data version it was released with. The data version is in `data/manifest.json`. A correction does not make your earlier build wrong.

**Do I fork or use the template?**
Use the template: **Use this template**, then **Create a new repository**. Do not fork it. See [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md).

**Can my repository be private?**
Yes, but then you must add your reviewer as a collaborator, and GitHub on a free plan will not enforce branch rules on a private repository. Public is the default.

**Can I use Claude or Claude Code?**
Yes. You are still the author. If you cannot explain a line, you cannot hand it in. Lessons teach each core mechanism by hand once before you use Claude Code for it.

**Who pays for Claude?**
Not decided yet. The course team will announce how students get access and any limit. Never put card details or keys in this repository.

**Does this work on Windows?**
Not decided yet. The course team will announce whether native Windows or WSL is supported. The check runs with plain `python` on Windows.

**Who reviews my pull request?**
A classmate you are paired with, and then the live trainer once. The course team announces pairs.

**Can I merge my own pull request?**
Only after your reviewer has approved it and CI is green (R5 in [`RULES.md`](RULES.md)).

**I committed a key. What do I do?**
Revoke it first, in the provider's dashboard. Then ask your trainer for help cleaning the history. Deleting the commit does not make it safe.

**What counts as a finding?**
Two documents or files that disagree, a missing file you need, or data that cannot be right. Open a `finding` issue on the course repository and write your assumption in `docs/decisions.md` while you wait.

**What about the capstone?**
Your team gets its own repository at capstone kickoff. This repository holds your individual builds.
