# Worked example (invented)

A small project-tracking app. Four messages arrived between 08:10 and 09:05 UTC.

## The batch

| # | Received | Message (summary) |
|---|---|---|
| 1 | 08:10 | "Exports fail with an error since this morning. This is the third time I am writing!!" |
| 2 | 08:25 | "Please delete my account and all my data." |
| 3 | 08:40 | "I think anyone can see other teams' boards if they change the number in the link." |
| 4 | 09:05 | Same sender as message 1: "Still broken." |

## Tickets

| Ticket | Kind | Deadline | Due | Owner |
|---|---|---|---|---|
| T-101 | bug, angry | 4 working hours | 12:10 | support |
| T-102 | deletion request | 30 days | 2026-12-05 | legal reviewer |
| T-103 | security report | urgent | now | security engineer |
| (msg 4) | duplicate of T-101 | | 12:10 (unchanged) | support |

## Escalation (first, before anything else)

T-103 went to Security Engineer Agent at 08:41 with the reported link pattern. No reply sent until security answers.

## Draft (T-101)

```text
Your exports have failed three times since this morning. We are sorry this keeps happening.
The team is checking export errors from today now. We will reply by 12:00 with the cause or a way around it.
Help page on exports: <docs link>
```

Bug report attached with the steps and the error text the customer pasted.

## Preparation (T-102)

Identity check as the privacy policy says, the runbook steps in order with `<account_id>` placeholders, the reply
draft confirming receipt. Nothing run.

## Batch metrics for the lead

- Tickets by kind: bug 1, deletion 1, security 1 (plus 1 duplicate linked).
- Oldest open: T-101, 55 minutes.
- Due in the next 24 hours: T-101.
- Urgent: 1 (T-103, escalated).
