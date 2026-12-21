# START HERE

The first thing to read after you create your repository. About five minutes.

## What is this repository?

The CUBE Forward Deployed AI Engineer course gives you one fictional client from the first week to the last. You do not write a new throwaway exercise each week. You build a chain of work in one repository:

```text
MB1  Data for AI: clean the seller's data, answer questions over it with Claude
 └─ MB2  Tool-using assistant: tool use and an MCP server
     └─ MB3  Discovery to agent: an agent with the Claude Agent SDK
MB4  Knowledge pipeline: documents to a retrievable knowledge base
 └─ MB5  Evals on your MB4 pipeline
     └─ MB6  Ship it: deploy, observe, guard and review
```

| Build | What you build | Kickoff | Demo |
|---|---|---|---|
| MB1 | Data for AI: profile, clean and structure a messy seller dataset, then answer seller questions over it with Claude | Mon Dec 21 | Mon Dec 28 |
| MB2 | Tool-using assistant: LLM API with structured output and tool use, plus an MCP server over a mock client system | Mon Dec 28 | Mon Jan 4 |
| MB3 | Discovery to agent: run a discovery brief, then build an agent with the Claude Agent SDK | Mon Jan 4 | Mon Jan 11 |
| MB4 | Knowledge pipeline: documents to a retrievable knowledge base, modeled on a client ontology | Mon Jan 11 | Mon Jan 18 |
| MB5 | Evals: golden dataset, grader and CI run on your MB4 pipeline | Mon Jan 18 | Mon Jan 25 |
| MB6 | Ship it: containerize, deploy, add observability, guardrails and a security review | Mon Jan 25 | Mon Feb 1 |

Kickoffs and demos happen in Monday Office Hours. Each brief is released at its kickoff.

Early work affects later work. Read [`FAQ.md`](FAQ.md) ("Does last week's work affect this week?").

## What is my job?

1. Create your own repository from this template (see [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md)).
2. Do each build on its own `feature/` branch cut from `dev` and hand it in as a pull request into `dev` in your repository. Work moves up the ladder `dev`, `stage`, `main`, forward only.
3. Explain your own work. Every build ends with a 3 to 5 minute Loom, camera on, your own voice. A build you cannot explain does not pass.
4. Review a classmate's pull request when asked.
5. Be honest. Say what you built, what you skipped, and what you are unsure about.

## Try it in two minutes

```sh
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
python checks/repo_sanity.py        # use python3 on macOS or Linux
```

You should see `PASS`. If not, fix that first and ask in the cohort channel.

## What should I read?

1. `START-HERE.md` (you are here)
2. [`GITHUB-GUIDE.md`](GITHUB-GUIDE.md): create your repo, branch, pull request, review
3. [`RULES.md`](RULES.md)
4. [`SUBMISSION-GUIDE.md`](SUBMISSION-GUIDE.md)
5. [`FAQ.md`](FAQ.md)
6. `briefs/MB1.md` when MB1 starts
