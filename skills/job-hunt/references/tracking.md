# Application tracking

## Local workspace

```text
~/JobHunt/                         # or the chosen private workspace
  config.json
  profile/
    seed-posting.md
    role-profile.md
    resume-original.<ext>
    facts.json
    resume.json
    links.md
    eeo.json
  applications/
    <YYYY-MM-DD>_<company>_<role-slug>/
      posting.md
      match.md
      resume.json
      <First>_<Last>_Resume_<Company>.docx
      <First>_<Last>_Resume_<Company>.pdf    # when available
      answers.md
  tracker.csv
  interview-bank.md
```

1. Save all runtime data in the selected workspace. Use company and role slugs made of letters, numbers and hyphens. If two distinct requisitions would have the same folder on the same date, append the requisition or a safe short suffix from the tracker ID to the role slug. Reuse the folder recorded in an existing row. Keep `folder` and `resume_file` relative to the workspace.
2. Create `tracker.csv` with these columns in order if absent. The CSV is the source of truth.

   ```csv
   id,date_found,company,title,location,work_mode,url,source,ats,match_score,status,date_ready,date_applied,resume_file,folder,next_step,last_update,notes,notion_page_id
   ```

3. Use `Found`, `Tailored`, `Ready to submit`, `Applied`, `Interviewing`, `Offer`, with exits `Rejected`, `Withdrawn`, `Skipped` and `No response`. A user checklist uses `next_step` beginning `User:`. Do not create a new status for blocked forms. Mark `Applied` only on user confirmation or clear employer evidence. Move to `No response` only after a checked 30-day wait per [inbox](inbox.md). A later confirmed employer reply supersedes `No response`.
4. When tailoring, reserve the row with `add`. Capture the verified posting, public URL and capture date in `posting.md`. Write `match.md`, tailored `resume.json` and the rendered file(s), then update the status and resume path. Use `answers.md` as the local form history. If any step fails, keep the last observed status and record a useful next step.

## Tracker commands

Use `config.python` or `python3`, quote values as separate arguments and set `TRACKER` to the bundled `SKILL_DIR/scripts/tracker.py`. Pass `--file` before the command. Use `--req-id` before the `field=value` arguments when known. Pass `location=` when location is unavailable. Use `field=` to clear a value.

```sh
"$PYTHON" "$TRACKER" --file "$WORKSPACE/tracker.csv" add --req-id REF-41 \
  'company=Example Employer' 'title=Operations Analyst' 'location=Remote' 'match_score=82'
"$PYTHON" "$TRACKER" --file "$WORKSPACE/tracker.csv" find \
  --company 'Example Employer' --req-id REF-41 --title 'Operations Analyst' --location Remote
"$PYTHON" "$TRACKER" --file "$WORKSPACE/tracker.csv" find \
  --company 'Example Employer' --title 'Operations Analyst' --location Remote
"$PYTHON" "$TRACKER" --file "$WORKSPACE/tracker.csv" update "$ROW_ID" \
  'status=Ready to submit' 'next_step=User: Review and submit'
"$PYTHON" "$TRACKER" --file "$WORKSPACE/tracker.csv" list --status 'Ready to submit'
```

`add` and `update` emit the saved row as JSON. `add` returns exit 3 and the existing row on duplicate. `find` emits a row or returns exit 1 when absent, and accepts `--id` as a direct lookup. `list` emits an array. The script stamps the discovery date and can stamp dates when a row first reaches `Ready to submit` or `Applied`. Provide an explicit `date_applied` for a known earlier date, or pass `date_applied=` when employer evidence verifies submission but the date is unknown. Application status changes use the script so an interrupted write leaves the previous CSV intact.

## Notion mirror

1. With opt-in and the correct private parent selected, search and reuse a matching `Job Search` page or make one. Give it an icon, cover and a short status callout. Explain that `Ready to submit` asks for user action and `Applied` means confirmed. Create or link an `Applications` database under it. Save the page and data-source IDs in `config.connectors.notion` as soon as known. If any operation has an unknown outcome, read before retrying.
2. Create Role (title), Company (text), Status (select), Match (number), Applied (date), Source (select), Work mode (select), Location (text), Link (URL), Next step (text), Last update (date), and Folder (text). Use one status color each: Found gray, Tailored blue, Ready to submit orange, Applied green, Interviewing purple, Offer yellow, Rejected red, Withdrawn brown, Skipped default, No response pink.
3. Create these views using available view tools and verify their settings. If a tool is missing, report it and provide the exact view settings to finish in Notion:

   - Default **Board by Status**, grouped by Status.
   - **Needs you**, showing rows where Status is Ready to submit or Next step starts with `User:`.
   - **This week**, table filtered to Last update within the current week.
   - **Calendar by Applied**, calendar using the Applied date.

4. Add an **Interview prep** section. Link it to a Notion notes index that points to the latest date and relative section in `interview-bank.md`. Keep the actual answers, feedback and practice notes local. The index contains only a date and a relative reference that the user can open in the local workspace.
5. At the end of each run, push local changes to the mirror. Find rows by `notion_page_id`, or recover a missing ID by matching the public Link and a local row ID marker in the Notion page body. Read before recreating a row after uncertain connector results. Save confirmed Notion page IDs back to CSV. On conflict, push the CSV's shareable values. Convert Next step to a generic label such as `User: Attach resume`, replacing any name, filename or private detail. Keep mirror writes to the properties above, public posting links, stable row markers and generic follow-up labels. Exclude private notes, full paths, contact details, answers, self-ID, resumes and Gmail text. If a sync step fails, keep the CSV and report the outstanding mirror changes.
