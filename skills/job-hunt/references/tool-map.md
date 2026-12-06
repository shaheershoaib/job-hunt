# Tool map

1. At phase start call `ToolSearch` once for the whole set of deferred tools needed in that phase. Include the exact short names and intended provider. Use tools already available directly. Read returned schemas to map argument names, and verify the provider because connector prefixes may vary. If `ToolSearch` is absent, use exposed tools and report any missing functionality.
2. Use local `Read`, `Write`, `Edit` and `Bash` for the workspace and bundled scripts. Use `WebSearch` for public role research and `WebFetch` for public pages and documented job feeds. Use browser text tools when a verified public page needs JavaScript.
3. Browser tools by provider:

   | Phase | Claude in Chrome (`mcp__claude-in-chrome__`) | Desktop Browser (`mcp__Claude_Browser__`) |
   | --- | --- | --- |
   | Connection check | `tabs_context_mcp` | `tabs_context` |
   | Read a posting | `tabs_create_mcp`, `navigate`, `get_page_text`, `read_page`, `find` | `tabs_create`, `navigate`, `get_page_text`, `read_page`, `find` |
   | Fill a batch | `tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `get_page_text`, `read_page`, `find`, `form_input`, `file_upload`, `computer` | `tabs_context`, `tabs_create`, `navigate`, `get_page_text`, `read_page`, `find`, `form_input`, `computer` |
   | Close agent-owned research tabs after use | `tabs_close_mcp` | Use a visible close tool if available |

4. The Desktop Browser uses a separate browser session with its own sign-ins. Announce the fallback and ask the user to attach the rendered resume on each tab. If neither browser is available, prepare local files, provide public form links and report the missing browser access. Leave application tabs open for review.
5. For Gmail load `search_threads`, `get_thread`. Read only.
6. For Notion setup load `notion-search`, `notion-fetch`, `notion-create-pages`, `notion-create-database`, `notion-create-view`, `notion-update-page`, `notion-query-data-sources`. For sync load `notion-fetch`, `notion-query-data-sources`, `notion-create-pages`, `notion-update-page`. Verify the workspace and destination selected by the user. If a view or page presentation option is unavailable in the connector, report the specific missing step.
7. For local scheduling load `list_scheduled_tasks` and `create_scheduled_task`. Check that the surface runs local tasks before creating a schedule. If these are unavailable, use the local Desktop scheduling controls or the manual cadence in [interview practice](interview-practice.md).
8. If connector discovery is available in setup, search for a job-search connector. Offer it if found and use it only with the user's consent for reading public listings; verify matches on the employer's site. Continue with public discovery when no suitable connector is available.
