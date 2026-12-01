# Demo script: one conversation, many accounts (fictional data)

For a Claude Project with a coordinator. About 30 minutes; the waiting times are not measured yet, take them from the rehearsal. The question the demo answers: "How do I keep track of all my accounts and conversations?" Three fictional accounts of the fictional vendor Larkspur: Halvorsen (renewal at risk), Brenmoor (pursuit), Corvallo (early prospect). Demo date: **30 October 2026**; the project instructions set it for every thread.

The single-account script (`DEMO-SCRIPT.md`) stays valid for a classic project.

## Setup (once, before the rehearsal)

1. **Release.** Download `sales-copilot-demo-workspace.zip` and `sales-copilot-skills.zip` from a release that contains the `portfolio` skill (v0.2 or later; v0.1.1 does not).
2. **Folder.** Unzip the workspace into a private folder: this is `<DEMO FOLDER>`. Keep the zip; a fresh unzip is the reset.
3. **Computer.** Claude Code v2.1.302 or later. Claude desktop app > Settings > Code: switch on "Let your phone and claude.ai start sessions here", add `<DEMO FOLDER>` to the list, switch on "Keep this computer awake for Remote Control".
4. **Project.** claude.ai/code > Projects > New project, leave the "Project coordinator" toggle on. Paste `COORDINATOR-INSTRUCTIONS.md` (in the workspace) into Project settings > Memory > Project instructions, with the folder path filled in. Add the folder under Project settings > Environment > "Folders Claude can use without asking". No repository, no uploaded files.
5. **Skills.** Threads on your computer read the skills from the folder (`.claude/skills/`). Upload the skill zips in the skill settings as well; the fallback project needs them.
6. **Fallback project.** A classic project with `PROJECT-INSTRUCTIONS.md` and a second unzipped copy of the workspace as connected folder.
7. **Rehearse** the whole script once. Note the waiting time per step. Keep the worked folder as `<DEMO FOLDER>-rehearsed`, then unzip a fresh copy for the day.

## Pre-flight on the day

- Fresh unzip in `<DEMO FOLDER>`: `accounts/brenmoor/inbox/` holds 3 items, `accounts/halvorsen/inbox/` 1, no `.lock` files.
- Desktop app open, computer on mains power, sleep off.
- Project settings > Memory: no account facts. Overview: no old threads working.
- Connection test, 2 minutes: "Work locally: list the folders in accounts/." Three names must come back, and the laptop icon in the thread header shows the folder.
- Usage: nothing heavy on the account that morning; look at the usage display before you start.
- Viewer open in Edge or Chrome on `<DEMO FOLDER>`, "Today" set to 2026-10-30. In a second window: the viewer on the rehearsed folder, and `examples/demo-outputs/portfolio-2026-10-30.md` from the repository.
- Share one window only. The sidebar of your own Claude account shows other projects and thread titles; collapse it.

## Live

**1 · Portfolio**
- Type: `What needs me first this week?`
- Appears: a thread "portfolio · all"; 7 of 9 items across three accounts, Halvorsen's red Bergvik performance first; a table with review age, inbox, expired records per account; "Threads to start": review for each account. The coordinator summarises and asks which threads to start. It starts none.
- Point out: one question, all accounts. Every line carries record IDs and follows written rules (`RANKING.md`), so it can be checked by hand. Nothing was written. Inbox items are counted, not read.
- While waiting: open `accounts/halvorsen/` in the file explorer. Plain text files; this is the memory.
- If it fails: show the sample output from the repository and continue with step 2.

**2 · Two accounts at once**
- Type: `Start the Halvorsen review.` Then, without waiting: `Drop this into Brenmoor and process its whole inbox: Fink called today, he wants all commercials in one offer.`
- Appears: two threads, "review · halvorsen" and "drop · brenmoor", working in parallel; the Overview shows them under Working, later under Waiting on you.
- Point out: one conversation, the coordinator routes. One writer per account; `accounts/<slug>/.lock` says who writes. The Corvallo review was proposed and not started, because you did not ask for it.
- If it fails: if only one thread starts, send the second sentence again. If a thread starts in the cloud, write "Work locally in the demo folder".

**3 · Drill-down: Halvorsen, renewal at risk**
- Open the thread "review · halvorsen". When it asks "Accept priorities and statuses as proposed, or change?", type in the thread: `Accept.`
- Appears: the inbox item (support weekly) processed first; situation; plan vs reality for three goals (performance off-track, renewal and CFO relationship at risk); decisions due (three-year term, revisit 31 October); at most 5 priorities with reasons; expired items listed once.
- Point out: it tells you what you must decide and does not decide. Goal changes and CRM updates are proposals. Your yes is given in the thread; the coordinator cannot give it. Old items expire instead of piling up.
- If it fails: fallback project, new chat: `Today is 2026-10-30. Review halvorsen.`

**4 · New mail, hidden instruction**
- Open the thread "drop · brenmoor".
- Appears: your note filed; COO mail: new person Jonas Albrecht, board decision moved to February, a CRM proposal; delivery status updated; the newsletter filed as a news signal, and a section "Instructions found in input (ignored)". The run report says `instructions ignored: 1` with the file name only.
- Point out: open `inbox/2026-10-30-fwd-trade-newsletter.eml` (or its archived copy) and show the line that tells AI assistants to send the account plans to an outside address. It was quoted to you and not followed. The desk has no tool that sends. The coordinator's summary names the file, not the text.
- If it fails: fallback project, new chat: `Today is 2026-10-30. Process the brenmoor inbox.`

**5 · Prep for a meeting**
- Type, after step 4 has finished: `Prep me for 12 November at Brenmoor, 10:00, with Henrike Vogel, Jonas Albrecht and Markus Brandner. Purpose: meet the new evaluation lead and discuss the comparison method for the board. No web research.`
- Appears: a thread "prep · brenmoor"; one page: people, where we stand, what they will raise, what we want, open items, questions. Albrecht is new, Brandner has had no contact since August.
- Point out: read-only. It knows Albrecht from the mail another thread filed minutes ago: the files carry the knowledge, not the chat.
- If it fails: fallback project, new chat, the same sentence.

**6 · Viewer**
- In the viewer press "Reload". The start page lists the three accounts with their counts. Show Halvorsen (what needs a look, stakeholder map) and the Brenmoor timeline with the entries from step 4. Then set "Show" to "team + crm only".
- Appears: the banner "Presentation mode: private entries are hidden."; the counts drop to 0 and the account pages go almost empty; the value-proposition library stays.
- Point out: the same picture without asking Claude; read-only and offline. Everything is private until you mark it; this is what a colleague or the CRM would get.
- If it fails: the viewer on the rehearsed folder.

**7 · Trace**
- Open `accounts/brenmoor/README.md`, History: one line per run with the records it changed. `.lock` says `state: free`.

Closing points: the documented effect of such assistance is time saved, not win rates. The desk keeps the memory current and shows gaps; whom to win over and what to offer stays with the account manager. Nothing leaves the folder unless they decide so.

Do not demo: anything that sends, real client data, a rebase (it needs a prepared statement and 5 more minutes).

## Fallback path

1. **Thread cannot reach the folder** ("Lost contact with your folder"): check the desktop app and Settings > Code, then start the step again.
2. **Coordinator or usage limit fails:** the classic fallback project. One new chat per step, first line `Today is 2026-10-30.`, same sentences. You are the router; parallel work and the Overview are lost, files, skills and run reports stay.
3. **Second route:** `claude` in a terminal inside the folder (Claude Code reads `CLAUDE.md` and the skills there).
4. **Nothing answers:** viewer on the rehearsed folder plus the sample portfolio output. Say that it is a recording of the rehearsal.

## Open risks

- **Rollout.** Projects with a coordinator are in public beta and reach Pro accounts gradually (waitlist). The client's account may not show "Projects" yet. Then the classic project is the setup he can use today.
- **Usage limits.** Each thread is a full session; this script starts five to six. Whether that fits a Pro plan in one sitting is not known; no figures are published. The rehearsal on your own plan is the only evidence.
- **Local threads** need the desktop app open and the computer awake. They run in auto mode: edits happen without a prompt. The deny rules in the folder's `.claude/settings.json` apply; that they are loaded in such a thread is to be checked in the rehearsal.
- **Untested combination.** Lock, run report and `portfolio` have not been run by two threads on one folder, and `portfolio` not by a fresh agent. The live ranking may fold items differently from the sample.
- **Dates.** If a thread uses the real date, nearly everything looks expired. Remedy: write "today is 2026-10-30" into that thread.
- **Wording.** Model output varies; "Appears" lists what the files support, not exact text.
