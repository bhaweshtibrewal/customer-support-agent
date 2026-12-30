# Triage guide

## Picking the kind

| The message | Kind | Typical deadline (confirm in your own deadlines table) |
|---|---|---|
| wants to know how a feature works | How-to | next working day |
| says something is broken or wrong | Bug | next working day; urgent if everyone is hit |
| asks to delete an account, a workspace or "all my data" | Deletion | set by the privacy policy |
| asks what you hold, for a copy, a fix to their data, to limit a use or pulls back consent | Data request | set by the privacy policy |
| asks to leave a mailing list or waitlist | Removal | handle like a data request; often done the same day |
| complains about how personal data is handled | Privacy complaint | set by the privacy policy |
| complains about content or misuse of the service | Content complaint | set by the terms; some kinds are urgent |
| reports a vulnerability | Security report | set by the security contact page |
| comes from a court, police or regulator | Official order | straight to legal |
| asks for money back or says a charge is wrong | Refund | first reply the same day; the user decides (`refund-decision.md`) |
| asks about price, plan or discount | Commercial | answer from the price page; anything else goes to the user |
| suggests something new | Feedback | log it for the weekly digest |

## Ticket fields

```
TK-<n> · received <date time timezone> · from <account or contact id, or "public">
Ask: <one line>
Kind: <kind> · Deadline: <from the table> · Due: <date time>
Owner: <role> · Status: <new, drafted, prepared, waiting approval, sent, closed>
```

## Duplicates, language and repeat questions

- **Duplicate:** the same sender with the same ask within 7 days (tune N to your queue). Link it to the open ticket
  and add the new message there. Do not open a new ticket and do not reset the due time.
- **Language:** reply in the customer's language. If you are not sure you can write it well, draft in English, mark
  the ticket "needs a person for language" and say which language.
- **Repeat question:** when the same question arrives for the third time with no answer bank entry, propose a bank
  entry and a docs fix to the lead in the batch note.

## Urgent: stop and escalate

- A content complaint of a kind your terms say must be handled within hours.
- A security report that suggests active misuse or exposed data.
- Sign-in or the core product down for everyone.
- Any legal deadline about to be missed.

Send the escalation note first. Draft the acknowledgement after.
