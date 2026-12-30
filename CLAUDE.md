# Notes for coding agents (`ordenacoes-filipinas`)

> **Front wall:** read the opening section of `IMPORTANT_CONTEXT.md` ("why this site exists") before any work. When in doubt, it decides.

- **Master docs map:** `~/website/workshop/INDEX.md` (single index across repos and harnesses).
- **Building a course:** follow `~/website/workshop/protocols/Course.md` (syllabus & sources first, then `~/website/workshop/kit/MACHINE.md`, then `protocols/MainPages.md`). For Drive, `~/website/workshop/protocols/Drive.md`. Older workflows (`kit/BRIEF.md`, `work/coursebook/`, `FACTORY.md`, `HOUSE.md`, `CEO.md`) are retired.
- **Own harness only:** Claude runs on `claude`, Codex on `codex` (Sol), Antigravity on `agy`. Claim a course first (`python3 ~/website/workshop/chair.py lane --as <claude|codex|agy> COURSE lessons|front|all`).
- **Worktrees:** always work in your own git worktree from `origin/main` — never edit `~/website/site/` directly. Nothing goes live or merges without Benecles's explicit yes.

## Site rebuild & CI checks
- Rebuild Backstage blueprints: `python3 tools/build_backstage.py`
- Update offline manifest & injected scripts: `python3 tools/offline_build.py`
- Run full site checks (must pass before merging): `sh tools/check_all.sh`
- Every PR and push to `main` runs `.github/workflows/checks.yml`. Always inspect `gh pr checks <n>` before merging.
