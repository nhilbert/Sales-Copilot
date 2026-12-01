---
name: new-account
description: Create a new account folder in the account workspace from the templates. Use when the account manager says "new account", "set up an account for", "add this company as an account". Needs only file read and write.
---

# New account

## Steps

1. Read `POLICY.md` and `CONVENTIONS.md` at the workspace root.
2. Ask for the display name if not given. Derive the slug: drop legal-form suffixes (Ltd, GmbH, AG, Inc, SA, …), then lowercase, letters, digits and hyphens only (e.g. "Example Industries Ltd" → `example-industries`). Show the slug; if the folder `accounts/<slug>/` exists, stop and say so.
3. Create `accounts/<slug>/` by writing its lock file first: `accounts/<slug>/.lock` with `state: held` (CONVENTIONS §15). Then create the subfolders `inbox/`, `archive/`, `episodes/`, `reviews/` (if empty folders cannot be created, create each with an empty `.gitkeep` file).
4. For every file in `templates/account/`: copy it into `accounts/<slug>/`, replacing `{{account}}` with the slug, `{{name}}` with the display name, `{{date}}` with today's date.
5. Append to `README.md` History: `- <today> · run: new-account · created {src: me <today>; vis: private}`.
6. Self-check (CONVENTIONS §14), then release the lock (`state: free`).

## Output

One line: folder created, and the next useful step ("drop anything you have on this account into its inbox, or tell me the goals"). Then the run report.

## Run report

End every answer of this run with the run report (CONVENTIONS §16): nine lines, this order, `none` where a line is empty, no text copied from input.

```text
RUN REPORT
account: <slug>
skill: new-account
date: <today>
records changed: <accounts/<slug>/ created | none>
needs you: <count — items | none>
proposals: <new or rewritten P- IDs (kind) | none>
instructions ignored: <count — item names | none>
next suggested skill: <skill — reason | none>
```

Next suggested skill: `drop — first material for the account`; `none` if the folder already existed.

## Never

- Fill in goals, stakeholders or other content from memory or the web. The account starts empty.
