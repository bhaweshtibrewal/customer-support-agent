<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Customer Support Agent: See who still waits for your answer and get a draft for each one. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Customer Support: no customer forgotten in your inbox

AI agent skill for any AI assistant or agent.

<h3>See who still waits for your answer and get a draft for each one.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/customer-support-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the invented worked example: she thinks she is on top of her mail, then the mailbox shows three people without an answer." width="100%"></picture></p>

</div>

**Customer Support Agent** is a free, open-source AI agent skill. It clears your support mail: who still waits, what is urgent, a draft for each and an answer bank made from answers you already gave. It never sends, pays or deletes. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Two customers, two numbers</h3>

<img align="right" src="assets/row-1.svg" alt="Two customers, two numbers: quoted from the worked example" width="470">

It finds where you gave different days or prices for one question and asks which one is true.

<br clear="all">

<h3>Dates that the law sets</h3>

<img align="right" src="assets/row-2.svg" alt="Dates that the law sets: quoted from the worked example" width="470">

A request to delete data gets its due date and a reply, ready for your yes.

<br clear="all">

<h3>Urgent goes first</h3>

<img align="right" src="assets/row-3.svg" alt="Urgent goes first: quoted from the worked example" width="470">

A quiet security report beats an angry bug report.

<br clear="all">

**What it won't do:** account onboarding (use the [Customer Success Manager Agent](https://github.com/bhaweshtibrewal/customer-success-manager-agent)) or designing the support process of a team (use the [Customer Success Lead Agent](https://github.com/bhaweshtibrewal/customer-success-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**"I think I am on top of my mail."** Export the mailbox and see. The script reads it on your machine, without network:

```text
$ python3 scripts/inbox_answers.py ida.mbox --me ADDRESS --save answers-draft.md
NO ANSWER YET: 3
   27 days  2026-11-14  f***@schule.example  "Invoice [number] shows the wrong month"
    3 days  2026-12-08  n***@schule.example  "Delete my data please"
ANSWERS YOU TYPED 3 TIMES OR MORE: 3
SAME ANSWER, DIFFERENT NUMBERS: 1
  answer 1: "After that your invoices stay readable for 30 days."
     30: in 3, last on 2026-11-30
     90: in 1, last on 2026-11-16
```

Shortened, from an invented mailbox that `examples/make_inbox.py` writes. The answers you type again and again become a draft answer
bank, and each one waits for your yes. A mail that only says it is from you is listed and never becomes an answer: export the folder of
sent mail too (`--sent FILE`) or use the full export by Google Takeout, which marks each mail. The name of a file proves nothing. No mailbox at hand? Paste your last replies with `---` between them. It does not see chat, phone
or whether an answer was right.

1. **Who waits.** Every conversation where the last word is the customer's, oldest first, with newsletters left out.
2. **The answer bank.** Made from replies you already wrote, in any language, each approved by you.
3. **Different numbers.** Where two customers read different days or prices for the same question.
4. **Dates by law.** Data requests, breaches, returns and card disputes, with links. Read on 31 December 2026.
5. **Refunds.** Yes, partly or no with the sum, the reason and three replies.
6. **A batch.** Urgent first, one draft per ask with its source, bug reports and requests prepared for you to carry out.

It writes drafts, tables and an answer bank. It never sends, pays or deletes.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/customer-support-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only customer-support-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/customer-support-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: your own mail addresses, the refund policy if there is one and where the answer bank should live. Skip any question, or say "reconfigure" later. No secrets are
stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/customer-support-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one Python script (standard library, no network). No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never send a reply, pay a refund or change data. Everything is a draft with "waits for your yes".
- Never guess. Not in an approved answer or the public docs: the draft says when they will hear and the question goes to the user.
- Never promise a fix, a date, a refund or a feature the user has not allowed.
- Urgent comes before drafting: data exposed, nothing works, a date by law that is close.
- One person writes "I". Never "our team" or "a colleague" when there is none.
- Never ask for a password, key or token. If one is pasted, tell them to replace it and keep it out of every file.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Who in my inbox still has no answer?"
- "Make an answer bank from my old replies."
- "Draft answers for today's open mails."
- "An angry customer wants a refund. Should I give it, and what do I write?"
- "A customer wants their account deleted. Prepare it."
- "Someone reported a security hole. What do we do first?"
- "Turn this angry message into a proper bug report."

## Example prompts

```text
Here is my mailbox export, mail.mbox. Who still waits for me, and which answers do I keep typing? My address is the one in the sent mails.
Here are 9 mails from today. Sort them, tell me what is urgent and draft the replies. I work alone and have no policy yet.
This customer paid 30 for a month and could not log in for 6 days. He wants everything back. What is fair and what do I write?
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Customer Support Agent is one folder in the open Agent Skills format (`skills/customer-support-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/customer-support-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install customer-support-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/customer-support-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only customer-support-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/customer-support-agent
mkdir -p ~/.agents/skills && cp -R customer-support-agent/skills/customer-support-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Customer Support Agent?

Customer Support Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It clears your support mail: who still waits, what is urgent, a draft for each and an answer bank made from answers you already gave. It never sends, pays or deletes.

### Does Customer Support Agent work with my AI assistant?

Yes. Customer Support Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Customer Support Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Customer Support Agent installed?

Run `npx skills add bhaweshtibrewal/customer-support-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Customer Support Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install customer-support-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/customer-support-agent
/plugin install customer-support-agent@customer-support-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/customer-support-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/customer-support-agent
cp -R customer-support-agent/skills/customer-support-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/customer-support-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/customer-support-agent/SKILL.md          the workflow (Agent Skills format)
skills/customer-support-agent/references/       tables, templates and the worked example
skills/customer-support-agent/scripts/          the scripts the skill runs
examples/                         files to try the scripts on
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only
pip install skills-ref && agentskills validate skills/customer-support-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/customer-support-agent/issues/new?template=agent-got-it-wrong.yml&agent=Customer%20Support%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/customer-support-agent/edit/main/skills/customer-support-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Customer Support Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
