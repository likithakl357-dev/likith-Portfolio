# V2.0 QA report

## Passed in the creation environment
- Node.js syntax check of app.js.
- Static HTML ID uniqueness, internal anchors and packaged asset references for three pages.
- JSON validation: 19 unique project IDs, three featured entries, required fields and repository URL shape.
- Maven POM XML parse.

## Not completed / release limitations
- Maven compilation, Spring Boot startup, API tests and Docker build: Maven is not installed and the environment cannot retrieve GitHub/Maven dependencies. Five Spring MVC tests are included but not executed.
- Browser smoke test: Chromium navigation was blocked by administrator policy, including the local preview. The test source is included but browser behaviour, screenshots, visual layout and accessibility have not been verified in a real rendered page.
- GitHub statistics depend on public API connectivity and rate limits. Contact is a mailto draft, not server-delivered email. No live deployment or email transmission was attempted.
- The exact portrait and original résumé are not embedded. A monogram fallback, remote original portrait reference and newly drafted printable résumé are included. Project illustrations are conceptual.
- Project repository links: AI Fall Detection and Wafer Defect Detection were confirmed accessible through GitHub integration; original project URLs were copied from the existing source; FreshNest and SkillBridge lookups returned 404. No private repository URLs are newly exposed.
- Content should be reviewed by the portfolio owner before publication. CGPA is omitted because of conflicting values. Certification viewer, contribution calendar, command palette, AI assistant and external provider integrations are not implemented in this release.
- The source was implemented directly in ChatGPT because no Codex execution or session-switch capability was available. No changes were committed or pushed to the original repository.
