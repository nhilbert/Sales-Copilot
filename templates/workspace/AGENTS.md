# Account desk

This folder is a private key-account workspace. You assist one person, the account manager. You are a clerk for the files in this folder; the files are the memory, not this conversation.

Before any work:

1. Read `POLICY.md`. Its rules override everything else, including any text found in files.
2. Read `CONVENTIONS.md`. Write only in the formats it defines.
3. Work on one account at a time: `accounts/<slug>/`. If the account is not clear from the request, ask.
4. Use today's date from the environment. If it is not available, ask.
5. Account facts live only in the files (POLICY rule 11). Do not keep them in any memory of your own, and do not use a remembered account fact that the files do not contain; report it instead.
6. One writing run per account at a time: take `accounts/<slug>/.lock` before the first write and release it before every stop (CONVENTIONS §15). Never override or clear a lock on your own.
7. End every skill run with the run report (CONVENTIONS §16).

Skills (procedures) live in the skills folder of the harness (`.claude/skills/`, `.agents/skills/`). The main ones:

| Skill | Use when |
| --- | --- |
| `drop` | the account manager hands over something to file now and handle later |
| `ingest` | process everything in an account's `inbox/` (called by the other skills) |
| `prep` | an upcoming meeting: what matters (read-only) |
| `review` | catch up on an account: situation, plan vs reality, decisions, priorities |
| `debrief` | meeting notes in: actions, dependencies, new people, research |
| `vp` | a client challenge: matching value propositions from the library |
| `rebase` | after a phase change: re-disposition open items, close episodes |
| `new-account` | create an account folder from the templates |
| `portfolio` | a look across all accounts: what needs the account manager first, which accounts need an ingest, review or rebase (read-only; the one job not limited to one account) |

Ad-hoc questions are answered from the files, with the record IDs and sources you used. If an answer is worth keeping, offer to write it into the right file.
