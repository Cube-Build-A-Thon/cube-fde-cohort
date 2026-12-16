# START HERE

Read this first after you fork the repository. About five minutes.

## What is this repository?

The CUBE Forward Deployed AI Engineer course gives you one fictional client to work on from the first week to the last. This repository holds the information about that client, the synthetic data, the brief for each build, and the checks that tell you whether you are on track.

You do not write one throwaway exercise per week. You build a chain of work:

```text
MB1  Analyze the seller's data
 └─ MB2  Put it behind an MCP server (uses MB1's data)
     └─ MB4  Reorder agent (uses MB2's tools)
         └─ MB6  Evals and CI (run on MB4 or MB5)
MB3  Discovery documents (feeds your capstone plan)
MB5  Contract and policy retrieval
Capstone  Your team builds for a client, from discovery to Demo Day
```

Early work affects later work. Read [`FAQ.md`](FAQ.md) ("Does last week's work affect this week?").

## What is my job?

1. Fork this repository and keep your fork up to date each week.
2. Do each build in its own folder, on its own branch, and hand it in as a pull request in your fork.
3. Explain your own work. Every build ends with a 3 to 5 minute Loom, camera on, in your own voice. A build you cannot explain does not pass.
4. Review a classmate's pull request when you are asked to.
5. Be honest. Say what you built, what you skipped, and what you are unsure about.

## Try it in two minutes

```sh
git clone https://github.com/<your-username>/cube-fde-cohort.git
cd cube-fde-cohort
python checks/repo_sanity.py        # use python3 on macOS or Linux
```

You should see `PASS`. If you do not, fix that before anything else, and ask for help in the cohort channel.

## What should I read?

In this order:

1. `START-HERE.md` (you are here)
2. [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md): fork, weekly update, branch, pull request, review
3. [`RULES.md`](RULES.md): what you must and must not do
4. [`SUBMISSION-GUIDE.md`](SUBMISSION-GUIDE.md): exactly what to hand in for each build
5. [`FAQ.md`](FAQ.md)
6. `context/` when you start MB1: who the client is and how the business works
7. The `BRIEF.md` in the build folder, when the build is released

## Where do things live?

See the table in [`README.md`](README.md).
