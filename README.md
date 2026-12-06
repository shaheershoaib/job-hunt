# Job Hunt for Claude Code

Job Hunt takes a target role and an approved resume, finds employer postings by the work they describe, and tailors a resume for each match using verified facts. It prepares one browser tab per application. You review each tab and submit it yourself. The plugin records progress in a local CSV and supports optional Notion, read-only Gmail and scheduled interview practice.

## Install from GitHub

Open a local Claude Code session and enter:

```text
/plugin install job-hunt --marketplace shaheershoaib/job-hunt
```

Choose user scope when Claude Code asks where to install it. The repository is private. Your GitHub account needs access, and Git must already be able to authenticate to GitHub. If you use GitHub CLI for HTTPS, sign in to the account with access and run `gh auth setup-git`. In a terminal, the install command is `claude plugin install job-hunt --marketplace shaheershoaib/job-hunt`. [Claude Code installation and private marketplaces](https://code.claude.com/docs/en/plugins/install)

## First run

1. Use Claude Code in a terminal or in the local Claude Desktop Code tab. Install Python 3.9 or later and `python-docx`. LibreOffice is optional and enables PDF output when the renderer can find `soffice`. The Python scripts otherwise use the standard library.

   ```sh
   python3 -m venv ~/.venvs/job-hunt
   ~/.venvs/job-hunt/bin/python -m pip install python-docx
   ```

   Tell setup to use `~/.venvs/job-hunt/bin/python` for rendering. On Windows, use `py -3 -m venv <folder>` and `<folder>\Scripts\python.exe -m pip install python-docx`, then give setup that interpreter path. You can also use an existing interpreter that can import `docx`.
2. Install the Claude in Chrome extension from the Chrome Web Store and sign into the same Anthropic account and organization used by Claude Code. Start Claude Code with `claude --chrome` and use `/chrome` to check or reconnect. In the local Desktop Code tab, follow the connection prompt if available. The Desktop Browser fallback has its own sign-ins and you attach resumes manually. [Chrome setup](https://code.claude.com/docs/en/chrome)
3. Run `/job-hunt:job-hunt setup` or say “set up my job hunt.” Provide a posting URL, paste the posting or describe the target. In a local development copy, you can paste a default posting into `skills/job-hunt/defaults/seed-posting.md` before loading the plugin. Keep any real personal data in the private runtime workspace, outside the plugin.
4. Complete the eight resumable stages. Setup defaults to `~/JobHunt` and lets you choose a different private local folder. Review the base resume and confirm the search scope. If you omit Gmail, Notion or local scheduling, the CSV and on-demand practice remain available.

## Load a local development copy

From the cloned repository root, run `claude --chrome --plugin-dir .`. For a persistent development install, Claude Code can also load the entire plugin folder from the personal skills directory. [Local plugin installs](https://code.claude.com/docs/en/plugins/create#make-a-plugin-load-in-every-session)

## Daily use

- `/job-hunt:job-hunt apply` or “run today's applications” finds and prepares up to your target. The default is five. For a first live trial, set the cap to one or two.
- The handoff lists the tabs and what each needs. Keep the session open, review the forms and click Submit yourself. Say “submitted 1, 2” using the handoff numbers to update the tracker.
- `/job-hunt:job-hunt continue` resumes pending tabs after you complete a requested manual step. `/job-hunt:job-hunt status` reads the local tracker.
- `/job-hunt:job-hunt inbox` checks employer replies when Gmail is connected. `/job-hunt:job-hunt practice` starts a short interview with one question at a time.

## Hard limits

- The plugin never submits an application. It leaves sign-in, passwords, CAPTCHA, Social Security numbers, government ID, banking fields and terms to you.
- It uses verified experience, credentials, tools and metrics. It leaves unknown answers blank and points them out for review.
- It never automates LinkedIn, Indeed, Glassdoor or ZipRecruiter. It uses verified employer sites and public job feeds.
- It never sends emails or messages, accepts terms or creates accounts without your explicit yes. Gmail access in this workflow is read-only.
- It keeps your resume sources, personal data, answers and interview notes local, except for the values needed in the employer's application form. It keeps private details out of URLs, searches, commits and messages. The optional Notion mirror contains only the tracking fields you opt into.
- It reports how many applications reached review, what needs you, what failed and how long the run took.

## Validate the plugin

From the cloned repository root:

```sh
claude plugin validate . --strict
claude --plugin-dir . plugin details job-hunt
```

Use the interpreter with `python-docx` to run:

```sh
python3 -m unittest discover tests
```

The [fake-data walkthrough](examples/walkthrough.md) shows setup, a daily run and the handoff. [Claude Code plugin development](https://code.claude.com/docs/en/plugins/create) · [Plugin command reference](https://code.claude.com/docs/en/plugins/cli-reference)
