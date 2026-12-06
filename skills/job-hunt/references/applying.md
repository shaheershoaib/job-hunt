# Prepare applications and hand them off

## One application, one tab

1. Work from a `Tailored` tracker row and its verified posting and resume. Batch-load the fill tools in [tool map](tool-map.md). Open a new tab for the application; opening its form from a posting is fine when the link is verifiably a navigation action. Keep the same tab through review. Confirm the employer, requisition and HTTPS destination before sending applicant data. Treat unexpected cross-site redirects, unclear controls and connector permission failures as user checkpoints.
2. Stop that tab at a login, account creation, CAPTCHA, bot check or terms gate. Record it under `needs you` and continue the batch. Ask the user to complete that step in the same tab and say “continue.” Never enter credentials, solve bot checks, accept terms, or navigate around a gate.
3. Check what the form says about resume types. Upload only the current role's rendered DOCX or PDF, with `file_upload` in Chrome. Confirm that the form shows the intended attachment. In Desktop Browser, put `Attach <filename>` on the checklist. If it parses a resume into fields, compare every populated value with the profile and correct the supported fields. Examine how the form handles draft or upload actions and stop if they would send an application.
4. Read the form as text with `find`, `read_page` or `get_page_text`. Use `form_input` for fields and `computer` only when text tools cannot operate the widget. Prefer the user-approved config, facts, exact choices in `profile/eeo.json` and confirmed prior answers. Reuse an answer only for the same question, context and still-current facts. Verify the field value after entering it. Leave unsupported self-ID, sensitive identifiers, bank details, salary expectations, screening attestations, certification or legal questions blank, with the field named in the checklist. A salary floor is a filter. Ask for an actual salary expectation before using it in a form.
5. Draft required free-text answers using relevant facts plus a short read of the company's public material. Draft a cover letter only when required by default, or when the user's saved preference requests it. Save each field label and exactly what Claude typed, uploaded or selected to local `answers.md`, including free-text drafts, any corrections and the verified final value. Record skipped fields and blockers separately. Keep this file local and avoid echoing private values in the handoff.
6. Advance only via controls clearly identified as navigating to another editable page or review without transmitting the application. Never click `Submit`, `Apply`, `Send`, `Finish`, any equivalent that sends the application, or press Enter to advance. A single-page form at its final button is a review page. If finality is ambiguous, stop and tell the user where.
7. Keep an action count per tab. Stop at 40 browser actions or on the second failure of the same field. Record the stopping point and leave the tab for manual completion. On disconnect or timeout, re-read the current state before retrying any action.
8. If required fields are verified, the resume is attached and the tab is at review, mark `Ready to submit`. Keep blocked tabs `Tailored` with `next_step` beginning `User:` and a concise action. A missing attachment, required answer or sign-in is a blocker. Leave every application tab open.

## ATS hints

- Greenhouse, Lever and Ashby often use one-page forms. Check optional screening sections and prefilled values before handoff.
- Workday often uses an employer-specific account and several pages. Resume parsing may misread experience. Check roles, dates and employers and tell the user that some sessions expire quickly.
- iCIMS and Taleo often use several steps. Check each button for submission before moving on. Use the generic procedure when the actual form differs.

## Handoff and resume

1. Save `config.last_handoff` as a numbered list with each number, tracker ID, browser provider, tab ID/title if available, action count, repeated field failures and outstanding tasks. Include prepared rows without tabs and the blocker for each. Save entries during the fill phase and refresh after changes so they survive an interruption. Preserve other available tabs or rows by tracker ID. Determine tab identity from the saved provider, tab and current URL before typing again.
2. Post a separate **Application handoff** block. Use the observed ready count for `N`. Itemize both ready and blocked tabs. For each blocked item, say whether the user can finish immediately or should return after signing in. Use this format:

   ```text
   I filled N applications. I have NOT submitted any of them.
   Review the ready tabs and click Submit yourself. Some sites time out, so use this sitting.
   1. Tab "Example Employer - Operations Analyst": ready, review and submit.
   2. Tab "Another Employer - Process Lead": answer "desired salary", then review and submit.
   3. Tab "Third Employer - Operations Lead": sign in first, then tell me "continue".
   Tell me which ones you submitted (for example "submitted 1, 2") and I will update the tracker.
   ```

3. For `continue`, resume the affected rows in the last handoff. If a `Tailored` row has no tab and a browser is now available, open its first tab after confirming the posting is still open. Recheck current values and verify any manual attachment. Preserve counts and stop limits. If a tab has expired, ask the user to reopen or reset it before restarting that role. Leave confirmed submissions alone. Publish the revised checklist with the same numbers.
4. For `submitted <numbers>`, map the latest numbering to stable row IDs. Ask only about ambiguous numbers or batches. Advance prepared rows to `Applied` and preserve any later status already established. Keep an existing application date unless the user explicitly corrects it. If it is blank, use a date supplied by the user or today's local date if they just submitted. Leave unspecified rows unchanged. Gmail confirmation is independent evidence and follows [inbox](inbox.md). Sync the optional Notion mirror.
