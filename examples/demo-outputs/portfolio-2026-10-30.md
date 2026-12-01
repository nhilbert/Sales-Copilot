# Sample output: portfolio on the demo workspace

Fictional data. `portfolio` run on `examples/demo-workspace` as shipped (nothing ingested yet), with today set to 2026-10-30 and the default budget of 7. All companies and persons are fictional.

This file is a reference for maintainers. It is not copied into the demo workspace, so that a demo run produces its own result.

```text
Portfolio · 2026-10-30 · 3 accounts · 7 of 9 items shown

Overdue or red
1. Halvorsen · Performance at the Bergvik plant is still red, and the plant manager blocks the renewal over it.
   DL-bergvik-performance red · ask J. Lindqvist: test script due today (A-20261026-02), joint test with IT on 4 Nov (A-20261026-01) · yours: no-rollback decision to revisit on 6 Nov (D-20261022-01) · plant manager S-dahl is a blocker · G-2 off-track (30 Nov), G-1 at-risk (31 Dec)
2. Brenmoor · The meeting with the CIO is 6 days overdue; no contact with the CIO for 72 days.
   A-20261009-02 due 24 Oct · yours · S-brandner, decision-maker, last contact 2026-08-19 · G-3 at-risk (31 Dec)
3. Halvorsen · The usage and cost overview for the CFO is 2 days overdue.
   A-20261014-01 due 28 Oct · yours · it waits for the licence usage figures, and that action has expired (A-20261014-02) · S-berg · G-3 at-risk (15 Nov)

This week
4. Halvorsen · The decision to offer the renewal as a three-year term with price lock is up for revisit tomorrow.
   D-20260601-01 revisit 31 Oct · yours · G-1 at-risk (31 Dec)
5. Corvallo · The one-page workshop agenda for the champion's pitch is due in 7 days; the COO has never been contacted.
   A-20261028-01 due 6 Nov · yours · S-ferri, decision-maker, never contacted · G-2 at-risk (30 Nov)
6. Halvorsen · No contact with the CEO for 132 days.
   S-nygaard, decision-maker, last contact 2026-06-20 · yours · the action to brief the CEO has expired (A-20260918-02) · G-1 at-risk (31 Dec)
7. Brenmoor · The renewal scope including Plant East is due for clarification with the Head of Quality tomorrow.
   A-20260922-04 due 31 Oct · yours · S-kessler · G-2 on-track (31 Jan 2027)

Not shown: 2 — Brenmoor 1 (this week), Corvallo 1 (next)

Accounts
| Account   | Phase       | Last review | Inbox            | Expired | Open proposals | Lock | Suggested           |
| Halvorsen | renewal     | 42 days     | 1 (since 29 Oct) | 3       | 2              | none | review              |
| Brenmoor  | pursuit     | 21 days     | 3 (since 27 Oct) | 7       | 1              | none | review, then rebase |
| Corvallo  | prospecting | 29 days     | 0                | 1       | 1              | none | review              |

Notes
- Halvorsen: priority 3 of the account plan has expired (A-20260918-02). 1 inbox item is not in this ranking.
- Brenmoor: 3 inbox items are not in this ranking; it may change after the ingest. Rebase candidate: 7 expired records, 4 of them in the open episode E-202609-pilot-north.
- Corvallo: both high-influence people (S-ferri, S-greco) have never been contacted.
- Open proposals waiting for your yes or no: 4, the oldest 10 days (P-20261020-01, Brenmoor).

Threads to start
1. review · halvorsen — last review 42 days ago, 3 expired, a listed priority expired; processes 1 inbox item first
2. review · brenmoor — 3 inbox items, 7 expired, last review 21 days ago
3. review · corvallo — last review 29 days ago, 1 expired
Later: rebase · brenmoor — after the review; needs your statement of what changed

Locks: none held
```

```text
RUN REPORT
account: all
skill: portfolio
date: 2026-10-30
records changed: none
needs you: 7 — halvorsen DL-bergvik-performance; brenmoor A-20261009-02; halvorsen A-20261014-01; halvorsen D-20260601-01; corvallo A-20261028-01; +2 more
proposals: none
instructions ignored: none
next suggested skill: review — halvorsen; 2 more threads proposed
```

## How the list follows from the rules

| # | Item | Class | Stake | Date | Folded in |
| --- | --- | --- | --- | --- | --- |
| 1 | DL-bergvik-performance | 1 (red) | off-track (G-2) | — | A-20261026-01, A-20261026-02 (episode), D-20261022-01 (same subject) |
| 2 | A-20261009-02 | 1 (overdue) | at-risk (G-3) | 2026-10-24 | contact gap S-brandner |
| 3 | A-20261014-01 | 1 (overdue) | at-risk (G-3) | 2026-10-28 | — (A-20261014-02 is expired, so only mentioned) |
| 4 | D-20260601-01 | 2 (revisit in 1 day) | at-risk (G-1) | 2026-10-31 | — |
| 5 | A-20261028-01 | 2 (due in 7 days) | at-risk (G-2) | 2026-11-06 | contact gap S-ferri |
| 6 | S-nygaard | 2 (decision-maker gap) | at-risk (G-1) | none | — |
| 7 | A-20260922-04 | 2 (due in 1 day) | on-track (G-2) | 2026-10-31 | — |
| not shown | DL-pilot-north | 2 (amber) | on-track (G-1, G-4) | 2026-11-05 | A-20261009-01, D-20261001-01 |
| not shown | S-greco | 3 (contact gap, technical) | at-risk (G-2) | none | — |

Halvorsen holds 4 of the 7 places, which is its cap (half the budget, rounded up).

Not candidates, by rule: the 11 expired records (Brenmoor 7, Halvorsen 3, Corvallo 1); actions due more than 14 days ahead (A-20261014-01 at Brenmoor, A-20261028-02 at Corvallo); decision D-20260901-01 (revisit in 31 days); the four open proposals (none older than 14 days); open questions and news signals.
