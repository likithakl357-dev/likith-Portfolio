# LIKITH. — Portfolio V2.0

Premium light-first portfolio for A.K. Likith Charan. This source release retains Java 21, Spring Boot 3.5.5, Maven, and framework-free HTML/CSS/JS. It reconstructs the original repository's application architecture and expands its project data. The original GitHub repository has not been modified.

## Run locally (Windows PowerShell)

Requirements: Java 21 and Maven 3.9+ on PATH. Check `java -version` and `mvn -version`.

```powershell
cd "D:\Likith-Portfolio-V2.0"
mvn clean spring-boot:run
```

Use the actual extracted folder path. Open http://localhost:8080. To build and run a JAR:

```powershell
mvn clean package
java -jar target/likith-portfolio-2.0.0.jar
```

### Frontend-only preview (no Maven required)

If Python 3 is installed, open a terminal in the extracted root and run:

```powershell
python -m http.server 8080 --directory src/main/resources/static
```

Open http://localhost:8080. The site falls back to the bundled JSON when the Java API is unavailable. Do not open index.html as a file: browsers may block the JSON fetch.

## Included

- Responsive light ivory/navy/gold design and persistent dark mode.
- Featured projects, searchable/sortable project catalog (19 entries), individual case studies, skills, experience, education, collaboration and contact sections.
- Local JSON source of truth plus Java REST API; no tokens or database required.
- Printable résumé page (browser Print / Save as PDF), keyboard navigation, reduced-motion handling, and basic search/social metadata.
- Optional live public GitHub counts, loaded by a visitor clicking a button; gracefully handles network errors and rate limits.
- Contact form validates inputs and opens the visitor's email application. No server-side message delivery or stored personal data is claimed.
- Docker deployment files, backend test sources, and frontend test scripts.

## Personalize before publishing

1. Copy your original `likith-charan.png` from the existing repository into `src/main/resources/static/images/`. The browser tries the local file, then the original public raw GitHub URL, and finally the bundled LC monogram. The actual original image was not available for local packaging.
2. Update `src/main/resources/static/data/projects.json` to add verified public repository, video or demo URLs and actual project media. Only `repo` is currently rendered. Featured artwork is a labelled concept illustration, not a real screenshot. FreshNest and SkillBridge source links were not publicly accessible during the check, so those URLs were not added. SkillBridge and the client perfume store are not published as separate case studies in this release. Some original repository URLs were retained without rechecking each independently.
3. Review the experience descriptions, project contributions, dates and résumé. CGPA was omitted because the existing site showed 8.74 while newer information said 8.78. No unverified certificate, award, grade, performance metric or client detail is claimed. The printable résumé is a newly drafted profile, not your existing uploaded résumé file.
4. Replace the illustrative visuals with original screenshots as available. Do not publish private source, client assets or secrets.
5. If you want real contact delivery, configure a server-side email provider with secrets in environment variables, rate limiting, validation and abuse protection. Do not put credentials into frontend JavaScript.

## API

| Endpoint | Response |
|---|---|
| GET /api/health | Application/version/status/project count |
| GET /api/projects | Complete catalog |
| GET /api/projects/{id} | One project or 404 |

## Deployment (Render Docker or compatible host)

Use Docker runtime with this Dockerfile and `/api/health` for health checks. The container defaults to port 10000 and respects `PORT`. For native Java deployment build with `mvn clean package` and start `java -jar target/likith-portfolio-2.0.0.jar`. Deployment is not performed by this ZIP.

## Tests

```powershell
mvn test
python tests/static_check.py
```

The static check requires Node.js and Python. Optional frontend smoke test: install `playwright` with `pip install playwright`, run `python -m playwright install chromium`, start the frontend preview on port 8765, then run `python tests/browser_smoke.py`. The smoke test mocks GitHub stats and the remote portrait; it does not send email. To override the browser binary set `CHROMIUM_PATH`.

See `QA_REPORT.md` for actual validation status. This is a source release; it is not a prebuilt executable JAR.
