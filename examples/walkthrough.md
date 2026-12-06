# Fake-data walkthrough

All names, postings and addresses in this walkthrough are fictional. The reserved `.test` URLs stand in for verified employer URLs. This is a dry run with no browser or connector calls.

## Setup

1. **Stage 1 of 8: Target role. Next: find the resume.** Alex chooses a temporary private workspace and supplies [the fictional Business Systems Strategist posting](seed-posting.md). Copy it to `profile/seed-posting.md` and record the target in `config.json`.
2. **Stage 2 of 8: Find the resume. Next: more about you.** Alex picks a fictional resume. Copy it to `profile/resume-original.docx` and record facts F001 through F003.
3. **Stage 3 of 8: More about you. Next: resume tweaks.** Alex supplies a fictional portfolio link, confirms ownership of the process map and skips other links. Record the link in `profile/links.md` and add F004 to [the fact bank](facts.json).
4. **Stage 4 of 8: Resume tweaks. Next: role research.** Before: “Worked on handoffs.” After: “Mapped the sales-to-billing handoff and identified six recurring causes of rework.” Reason: the seed calls for workflow mapping, and F001 supports the metric. Alex approves. Save [the approved JSON](resume.json) and render `profile/Alex_Example_Resume.docx`.
5. **Stage 5 of 8: Role research. Next: interview practice routine.** Extract “map sales-to-billing workflows,” “triage change requests,” and “write acceptance criteria.” Record CRM, Sales Operations, Finance, reporting, and mid-level individual contributor scope. In a live session the title list has sources. This dry run uses the following 15 suggestions, which Alex accepts.

   | Family | Titles |
   | --- | --- |
   | Enterprise applications | Business Systems Analyst, Business Applications Analyst, Enterprise Applications Analyst, CRM Business Analyst, CRM Product Analyst |
   | Revenue operations | Revenue Operations Analyst, Revenue Systems Analyst, Sales Operations Systems Analyst, GTM Systems Analyst, CRM Operations Analyst |
   | Process improvement | Business Process Analyst, Process Improvement Analyst, Operations Enablement Analyst, Workflow Analyst, Process Design Analyst |

6. **Stage 6 of 8: Interview practice routine. Next: applying setup.** Create `interview-bank.md`. For example, “How did you find the root causes of rework?” uses F001 for STAR practice. Alex chooses a 15-minute manual cadence on Monday, Wednesday and Friday. No local scheduler is used in this dry run.
7. **Stage 7 of 8: Applying setup. Next: tracking and inbox.** Assume Chrome is connected for the simulated run. Alex chooses remote roles in Canada, is authorized in Canada, needs no sponsorship, excludes the current employer, skips the salary floor and leaves salary expectations unset. Set the daily target to two, the threshold to 70 and max age to 30 days. Alex declines to store self-ID answers, so `profile/eeo.json` is `{}`.
8. **Stage 8 of 8: Tracking and inbox. Next: daily run.** Create `tracker.csv`. Alex skips Notion and Gmail. Set `setup_stage` to 9 and show `/job-hunt:job-hunt apply`.

## Daily run

1. **Step 1 of 6: Inbox check.** Gmail is off.
2. **Step 2 of 6: Discover.** Search the mock feeds for “map sales-to-billing workflows” and “write acceptance criteria.” Find a Revenue Systems Analyst at Lantern Example Logistics, requisition `REV-41`, and a Process Improvement Analyst at Orchard Example Supply, requisition `PROC-19`. Both simulated postings are current and remote within Canada.
3. **Step 3 of 6: Match and filter (2 of 2 checked).** Both pass the filters and dedupe. Lantern scores 86 (45 responsibilities, 15 systems, 13 domain, 13 seniority). Its `match.md` records these three reasons:

   ```text
   Maps the sales-to-billing handoff and owns routing acceptance criteria.
   Uses HubSpot and works with Sales Operations and Finance.
   Matches mid-level scope, with more reporting ownership than the seed.
   ```

   Mark HubSpot `covered (F002)`, workflow mapping `rewordable (F001)` and Jira `gap`. Orchard scores 78. A third fictitious posting with the seed's exact title and unrelated duties scores 25 and is dropped.

4. **Step 4 of 6: Tailor (2 of 2 done).** Register both as `Found`. Capture `posting.md` and `match.md`, create tailored JSON from the accepted base, and use F002 first at Lantern. Leave Jira out. Render `Alex_Example_Resume_Lantern_Example_Logistics.docx` and the corresponding Orchard resume, then mark both `Tailored`.
5. **Step 5 of 6: Fill (2 tabs opened).** In the simulated Lantern tab, attach the correct resume, verify the parsed fields and stop at review. Its status becomes `Ready to submit`. In the Orchard tab, leave the required salary expectation blank, record `User: Answer desired salary` and leave its status at `Tailored`. Save both sets of actual input values in private `answers.md` files.
6. **Step 6 of 6: Hand off.** No tabs are closed. The ready count is one of two, because the Orchard form needs an answer. Report the measured elapsed time in a live run.

**Application handoff**

```text
I filled 1 application. I have NOT submitted any of them.
Review each tab and click Submit yourself. Some sites time out, so use this sitting.
1. Tab "Lantern Example Logistics - Revenue Systems Analyst": ready, review and submit.
2. Tab "Orchard Example Supply - Process Improvement Analyst": answer "desired salary", then review and submit.
Tell me which ones you submitted (for example "submitted 1, 2") and I will update the tracker.
```

Alex says “submitted 1.” Update only the Lantern row to `Applied` and set `date_applied`. Orchard remains `Tailored` until its outstanding step is handled or Alex confirms submission.

## Exercise the local scripts

From `job-hunt/`, run the following with a `python3` that can import `docx`. These commands use a temporary directory and the fake fixtures.

```sh
demo_dir=$(mktemp -d)
python3 skills/job-hunt/scripts/render_resume.py examples/resume.json examples/facts.json "$demo_dir"
python3 skills/job-hunt/scripts/tracker.py --file "$demo_dir/tracker.csv" add --req-id REV-41 \
  'company=Lantern Example Logistics' 'title=Revenue Systems Analyst' 'location=Remote, Canada' \
  'work_mode=remote' 'match_score=86'
python3 skills/job-hunt/scripts/tracker.py --file "$demo_dir/tracker.csv" list
```
