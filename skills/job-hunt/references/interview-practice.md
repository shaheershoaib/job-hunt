# Interview practice

## Build and refresh the bank

1. Save `interview-bank.md` in the workspace. Maintain five groups: role work from the profile's responsibilities; behavioral questions mapped to fact IDs for STAR stories; tools and systems; company-specific questions for `Applied` or `Interviewing` roles; questions to ask the interviewer.
2. Use the approved role profile, fact bank, applied postings and public interview write-ups. Skip login-walled sources. Cite role and company sources locally and tag each company-specific item with the tracker ID. Untested answers remain unverified until the user confirms them.
3. After practice, append a dated notes section with each question, the user's answer, feedback and a grounded improved answer. Keep all this local. If opted in, refresh only the local notes pointer in the Notion prep index.

## Run an interactive session

1. Read the bank, role profile and tracker. If Gmail is set up, check replies using [inbox](inbox.md) and put new interviews first. Refresh question groups from relevant new postings. Prioritize `Interviewing` companies over `Applied` companies unless the user chooses a different role.
2. Select three to five questions suited to the available time. Ask one and stop for the user's answer. After each reply, give specific feedback tied to the work, then show an improved answer using only confirmed facts. For behavioral questions use situation, task, action and result. Ask for missing metrics or scope and leave them out until confirmed.
3. Save the exchange locally, then ask the next question. Close with at most two specific practice points. Sync the optional metadata mirror if connected.

## Set the cadence

1. Ask which days, local times, timezone and session length the user wants. Save the agreed cadence and distinguish `local`, `manual` and `off`. Schedule only when accepted.
2. In a local Desktop Code session, look for a matching local task with `list_scheduled_tasks`. Reuse it if it already matches. When supported, use `create_scheduled_task` once with the agreed cadence, a name such as `job-hunt-interview-practice`, and the private workspace as the working folder. Verify whether it was created before attempting a retry. Save the confirmed ID in `config.cadence`.
3. Use this prompt, with the chosen local workspace as the working folder. If a path must be explicit, use the resolved local path to `interview-bank.md` (normally `~/JobHunt/interview-bank.md`). Use a local task only.

   ```text
   Start a Job Hunt interview practice session in this local workspace. Read interview-bank.md,
   tracker.csv and profile/role-profile.md here. If the Job Hunt skill and read-only Gmail are
   available, check for replies and prioritize new interviews. Pick 3 to 5 questions, with
   Interviewing roles first. Ask only the first question and wait for the user to open and
   answer in this session. Give role-specific feedback after each reply, save the answer and a
   fact-backed improved version locally in interview-bank.md, then ask the next question. If
   the user is unavailable, leave the first question pending. Never simulate their answers.
   ```

4. If only the Desktop scheduling UI is available, use **Code**, **Scheduled**, **New task**, then select **Local** or turn on **Only on this computer**, depending on the UI. Use the private workspace and set the agreed cadence. Use a custom schedule for multiple weekdays if the weekly preset allows only one. Verify the task exists before recording it as local. Use the manual fallback if local creation is unavailable. A cloud task cannot read this workspace. Tell the user to type `/job-hunt:job-hunt practice` or “interview practice” on the chosen cadence. [Anthropic’s local scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks)
