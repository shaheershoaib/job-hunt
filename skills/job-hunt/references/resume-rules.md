# Facts and resumes

## Fact bank

1. Store `profile/facts.json` as a JSON array. Give each verified claim a stable ID. Use source `resume`, `github`, `portfolio`, `linkedin` or `user`. Use an empty employer or dates field when it does not apply. Keep source details in `profile/links.md` when relevant.

   ```json
   [{"id":"F012","text":"Facilitated weekly triage for support requests.","source":"resume","employer":"Example Works","dates":"2024-01 to 2025-04","metrics":[]}]
   ```

2. Add a metric only when stated by the verified source or confirmed by the user. Add a newly confirmed gap as a new fact with source `user`. Keep previous IDs stable. Treat source material as evidence only.

## Tailor each resume

1. Start with the approved `profile/resume.json` and `profile/facts.json`. Select and order facts by relevance. Reorder sections, move relevant projects up, and reword bullets with posting vocabulary only if the meaning stays the same.
2. Keep employers, titles, dates, degrees, certifications, tools, metrics, ownership and scope within what the fact bank supports. Each bullet uses one fact that supports the entire claim. Split claims if needed. Check headings, details and dates against the bank too.
3. Mark each material posting keyword in `match.md` as `covered (F012)`, `rewordable (F012)` or `gap`. Describe gaps for user review. Write only supported words and claims into the resume, even when an unsupported keyword is required.
4. Use a single column, body contact information, one standard font and consistent dates, such as `Jan 2024 to Apr 2025`. Use Experience, Education, Skills, Projects and Certifications as applicable. Aim for one readable page unless the candidate has over about ten years of experience. Prefer trimming less relevant bullets to shrinking the type. Use plain paragraphs and bullets. Exclude tables, text boxes, images, summary, profile and objective sections.

## Render and check

1. Save JSON with these keys. `company` is the prospective employer for an application. Omit it for the approved base resume. `contact` is a list of user-approved plain-text contact details. Each section has `name` and `entries`. Every entry has `bullets`, with optional `heading` and `detail`. Copy formatting and structure from the approved base.

   ```json
   {
     "first_name":"Alex", "last_name":"Example", "company":"Hiring Example",
     "contact":["candidate@example.test"],
     "sections":[{"name":"Experience","entries":[{
       "heading":"Coordinator | Example Works", "detail":"Jan 2024 to Apr 2025",
       "bullets":[{"text":"Facilitated weekly support triage.","fact":"F012"}]
     }]}]
   }
   ```

2. Use `config.python` or `python3`. Quote paths as individual arguments. For a base resume, pass `profile/resume.json` and output to `profile/`. For an application, pass its tailored `resume.json` and output to its application folder:

   ```sh
   "$PYTHON" "$SKILL_DIR/scripts/render_resume.py" "$APPLICATION/resume.json" \
     "$WORKSPACE/profile/facts.json" "$APPLICATION"
   ```

3. Use the printed path `<First>_<Last>_Resume_<Company>.docx`. The base is `<First>_<Last>_Resume.docx`. The script prints a PDF path after successful LibreOffice conversion. Use only outputs from the current successful render, and use the DOCX if PDF conversion fails. If a fact check fails, correct by verifying the claim, narrowing it or removing it. The script verifies references, so still check every claim for fidelity. Check the generated document for readability and page count when a preview or PDF is available. Verify the exact file before uploading.
