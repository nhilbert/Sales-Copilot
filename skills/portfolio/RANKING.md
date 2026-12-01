# Portfolio ranking rules

Used by the `portfolio` skill. The rules are mechanical on purpose: the same files and the same date must give the same list, and the account manager must be able to check any line by hand. There are no scores and no weights, only classes and a fixed sort order.

These rules live in the skill folder for now. They are meant to move into `CONVENTIONS.md`, so that the viewer can use the same ranking.

Everything below uses **Current** sections only, and today's date.

## 1. Terms

- **Expired**: a leased record (Q, A, N, DL) whose status is not `done`, `dropped`, `parked`, `answered`, `acted` or `closed` and whose `review_by` is before today (CONVENTIONS §8). Expired records are counted, never ranked.
- **Days** are calendar days. **Overdue** means the date is before today. A date written `unknown` is neither due nor overdue.
- **Unprocessed inbox item**: a file in `inbox/` other than `.gitkeep` that is not listed in `archive/INDEX.md` (CONVENTIONS §12).
- A missing or unreadable setting is `unknown`. Nothing is guessed (POLICY rule 9).

## 2. Candidates

Per account, from Current. Expired, parked, dropped, done and closed records are never candidates.

| Kind | Record | Condition |
| --- | --- | --- |
| delivery risk | DL | `status` is `red` or `amber` |
| action | A | `status` is `open` or `waiting`, and `due` is overdue or at most 14 days ahead |
| decision | D | `status` is `active`, and `revisit` is overdue or at most 14 days ahead |
| old proposal | P | `status` is `open`, and the date in its ID is more than 14 days back |
| contact gap | S | `influence` is `high`, and `last_contact` is `unknown` or older than the account's `coverage_window_days` |
| goal gap | G | `status` is `off-track` or `at-risk`, and no other candidate serves the goal (§4) |

Actions without a due date, open questions and news signals are not candidates. They belong to the account's own `review`.

## 3. Items: one line per issue

Several candidates often describe one issue. Fold them, in this order; each candidate is folded once.

1. **Delivery.** A delivery risk takes in the candidate actions and decisions that work on it: those that carry the episode dealing with it, and those whose title, `basis` or `blockers` name the same subject. The delivery record heads the item.
2. **Episode.** Remaining candidates with the same `episode` form one item.
3. **Dependency.** A candidate action and a candidate action it `depends_on` form one item.
4. **Contact.** A contact gap joins the item that contains an action naming that person under `stakeholders`: the action is the way to close the gap. Contact gaps left over in one account form one item together.

Where no record heads the item by rule, the record with the earliest date heads it.

An expired record is never an item and never a reminder. If the record that was meant to deal with an item has expired (the action to close a contact gap, the action another one waits for), the item says so in a few words. That is a reason for a review.

Each item is marked **yours** if any record in it is an action with `owner: me`, a decision, a proposal or a contact gap. Records in it that someone else owns name that owner as the person to ask.

## 4. Stake: the goal an item serves

Find the goals (G) the item serves. Use the first kind of evidence that applies:

1. the account's Priorities list names a goal next to one of the item's records;
2. a goal's own text names one of the item's records or people, or an AVP record's `client_need` links a goal to one of the item's people;
3. the item's records plainly work on what the goal measures.

If none applies, the item has `no goal`. Say so in the output; it is a finding.

The item's **stake** is the worst status among those goals, in this order: `off-track`, `at-risk`, `on-track`, `no goal`.

## 5. Urgency

| Class | Heading in the output | An item is in the class if one of its records is |
| --- | --- | --- |
| 1 | Overdue or red | an overdue action · a decision past its revisit date · a delivery item on `red` |
| 2 | This week | an action due, or a decision to revisit, today or within 7 days · a delivery item on `amber` · a contact gap for a person with `buying_role` `decision-maker` or `economic` |
| 3 | Next | any other candidate |

An item takes the most urgent class among its records.

## 6. Order

Sort all items of all accounts together:

1. urgency class, 1 first;
2. stake: `off-track`, `at-risk`, `on-track`, `no goal`;
3. date: the earliest due or revisit date among the item's records; items without such a date come last;
4. account slug, A to Z.

## 7. Budget

- The **portfolio budget** is 7 items, unless the account manager names another number.
- One account takes at most half the budget, rounded up (4 of 7), and never more than its own `reminder_budget`. An item beyond that is skipped and the next one takes its place.
- Everything not shown is a count per account with its urgency class. The account's `review` shows it.

## 8. Account state

Per account, work out these signals.

| Signal | Rule |
| --- | --- |
| inbox | number of unprocessed inbox items, and the oldest date found in their file names |
| review age | days since `last_review`; `unknown` counts as due |
| expired | number of expired records |
| decision overdue | an active decision past its revisit date |
| old proposal | an open proposal older than 14 days |
| stale section | `updated` of `account-plan.md`, `stakeholders.md` or `value-proposition.md` older than `stale_after_days` |
| broken priority | the Priorities list names a record that is expired, done, dropped or parked |
| episode | an open episode with three or more expired records, or opened more than 90 days ago |
| lock | `.lock` exists and does not say `state: free` (CONVENTIONS §15). Active if `started` is at most two hours ago. Stale if older, or if the time cannot be read and the date is before today |

The suggested next step for the account follows from the signals:

| Suggested | When |
| --- | --- |
| `wait` | the lock is held and active: another run is writing the account |
| `clear lock` | the lock is stale: only the account manager clears it |
| `review` | review age above 14 days or unknown, or at least one expired record, or a decision overdue, or an old proposal, or a stale section, or a broken priority. `review` processes the inbox first, so no separate ingest is needed |
| `ingest` | unprocessed inbox items, and none of the review signals |
| `ok` | none of the above |

In addition, an account is a **rebase candidate** if it has five or more expired records, or the episode signal. A rebase comes after the review and needs the account manager's statement of what changed.

For an account whose `phase` is `dormant`, only the inbox and lock signals count.

## 9. Threads to propose

- One line per account that needs a run: `<skill> · <slug>`, then the reason in a few words.
- At most one writing run per account at a time (CONVENTIONS §15). An account with unprocessed inbox items and review signals therefore gets one `review` line that mentions the inbox.
- No line for an account whose lock is held. A stale lock goes under "needs you" instead.
- A rebase candidate is listed under "Later", after its review.
- Order: accounts by their highest-ranked item; accounts without an item after them, by number of signals.
