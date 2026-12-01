---
name: prep
description: Prepare the account manager for an upcoming meeting with one page, the people, where we stand, what they will raise, what we want, open items both ways, questions to ask. Read-only. Use when they say "prep me for", "meeting with X tomorrow", "what do I need to know before", or paste a calendar invitation.
---

# Prep

One page before a meeting. Read-only: this skill changes no files unless the account manager asks to save the page.

## Inputs

- Account, meeting date, attendees (names or roles), purpose. Take what the request or a pasted invitation gives. If attendees or purpose are missing, ask once; if still missing, prepare for the account in general and say so.

## Steps

1. Read `POLICY.md` and `CONVENTIONS.md`.
2. Read-only runs take no lock (CONVENTIONS §15). If `accounts/<slug>/.lock` says `state: held`, say in one line who is writing the account and since when; the page may then show a half-written state.
3. If `inbox/` is not empty, ask whether to ingest first (it changes files). Do not ingest silently. If accepted, this run writes: take the lock before the ingest and release it after.
4. **People**: match attendees to S- records. For each: role, buying role, influence, stance, personal win, last contact, and their last three History entries. Unknown attendee → say so; offer research (public role only, POLICY 6–7) and run it only if accepted.
5. **Since last contact** with these people: comm-log entries, decisions, delivery changes, news (N-) about their company or unit.
6. **Open items both ways**: open A- records where they are owner or stakeholder (what they owe us) and where `owner: me` concerns them (what we owe them). Flag overdue ones.
7. **What we want**: goals (G-) and active AVP- records that concern these people's roles or units. Propose a meeting objective in one sentence if the account manager has not stated one.
8. **What they will likely raise**: open delivery issues (DL- amber/red), unanswered questions they asked, objections recorded as `signal:` entries.
9. **Parked but possibly relevant**: search parked and dropped records and `archive/episodes/` for these stakeholders and topics; list at most three, marked "parked".
10. Respect the reminder budget for open items; show the rest as a count.

## Output (one page)

```text
Meeting: <name> · <date> · <attendees>
Objective (proposed): <one sentence>

People
- <Name> (<role>) — stance · influence · last contact <date> · cares about … · personal win …

Where we stand            — 3–5 lines, with record IDs
What they will raise      — bullets
What we want out of it    — bullets, tied to G-/AVP- IDs
Open items                — we owe · they owe (IDs, due)
Questions to ask          — 3–5
Watch-outs                — risks, sensitivities, contradictions
Parked, maybe relevant    — at most 3
```

Every statement carries the record ID or source it came from. If the request itself contained a new fact about the account, say that it was not filed (POLICY rule 11).

After the page, the run report.

## Run report

End every answer of this run with the run report (CONVENTIONS §16): nine lines, this order, `none` where a line is empty, no text copied from input.

```text
RUN REPORT
account: <slug>
skill: prep
date: <today>
records changed: <none, unless an ingest ran or the page was saved>
needs you: <count — items | none>
proposals: <new or rewritten P- IDs (kind) | none>
instructions ignored: <count — item names | none>
next suggested skill: <skill — reason | none>
```

Next suggested skill: `ingest` if the inbox holds unprocessed items; `drop` if the request contained a new fact that was not filed; otherwise `debrief — after the meeting`.

## Never

- Write files without an explicit request. If asked to save: `accounts/<slug>/reviews/prep-<date>-<meeting-slug>.md`, under the account lock (take, write, release).
- Draft messages to the attendees.
