# Changelog

All notable changes to Customer support are listed here. Versions follow semantic versioning.

## v0.6.3

- Fixed: answers typed below the quoted mail, as Thunderbird does it, were dropped without a word. They are read now when nothing or only
  a greeting stands above the quote.
- Fixed: the line above a quote ("On Mon, 2 Dec 2026, Anna wrote:") stayed in when the mail program had broken it in two. It could show up
  as an answer of yours with different numbers.
- Fixed: "10 - 20 days" in one reply and "10 - 30 days" in another were not reported, because a range was taken for a phone number. The same
  held for two different dates such as the 2nd and the 9th of a month written in numbers.

## v0.6.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.1

- The page has a new title: "Customer Support: no customer forgotten in your inbox". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.

## v0.6.0

- Fixed: a mail with your address in From, sent by somebody else, could become an "approved answer" in the draft. A mail counts as yours only in a file you name with the new `--sent FILE`, or with the label Sent in an export where every mail has the marks of Google Takeout. One mail without them and no label in that file counts. All others are listed as "says it is from you, look", also without a date or from long ago. **If your export is not from Google Takeout, add the folder of sent mail.** The label is the weaker proof, because a forged mail can hide in the text of another one: the script says how many mails count by label only. `--sent` is the sure way.
- Fixed: a copied Message-ID could push a real mail out. A mail is a double only with the same id, sender and words. The number of doubles is printed.
- Fixed: what stands behind the `?` or `#` of a link, for example a token for a new password, could be seen on the screen and in the saved answer. It is cut everywhere now at the first `?`, `#`, `;` or `&`, also when the link is broken over two lines. A password before its `@` is cut too. A long random part of the path is shown as `...`: put the full link back by hand. **Look into drafts you saved with an older version before you share them.**
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: one mail dated in the future, for example spam from "2038", pushed all real mail out of the last 90 days, so nobody seemed to wait. A mail dated later than tomorrow counts as one without a date.
- Fixed: a small mail with a long line of hyphens or many open HTML tags kept `inbox_answers.py` busy without an end.
- Fixed: one broken subject, sender, date or character set ended the run with an error. A mail that cannot be read is counted as NOT READ now and the others are read.
- Fixed: a subject could write false lines into the report.
- Fixed: the link in a saved draft kept addresses and numbers. It is cut at its `?` or `#` and masked like the text. **Look into drafts you saved with v0.5.0 before you share them.** A long number in the path is masked too, so put the full link back by hand.

## v0.5.0

- New: `scripts/inbox_answers.py` reads an exported mailbox on your machine: who still has no answer, which replies you type again and again and where two customers got different numbers. It saves a draft answer bank. No network. Tests and an invented mailbox included.
- New: `references/deadlines.md`: which answers have a date by law, with links. Read on 31 December 2026.
- Changed: a founder with no policy, no answer bank and no team is the default. `SKILL.md` starts with a result and is shorter.
- The checks on GitHub run the tests.

## v0.4.0

- New: a refund helper. It takes your policy (or a plain default you agree to), what happened and what was paid. It answers yes, partly or no with the reason and gives three replies. It never promises or pays.
- A refund reply now names the next step and the time you gave. It no longer points to a person who may not exist.
- Works for one person: with no team, "the lead" is you. A missing deadlines table no longer stops the work.
- The checklist, the tone guide and the templates give the same rule on promises.
- The worked example no longer turns "the third time I am writing" into three failures.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `customer-support-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
