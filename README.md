# Ordenações Filipinas (`benecles.dev`)

A paper-inspired reading collection for UFRGS law-school study guides.

Live: https://benecles.dev/

## Live courses (7 courses · 216 pages · 692 SVG figures)

| Course | Folder | Pages | Notes |
|---|---|---:|---|
| Controle de Constitucionalidade | `courses/controle-de-constitucionalidade/` | 38 | 36-lesson guide organized by the 9 blocks of `DIR03027` |
| Direito Constitucional I | `courses/direito-constitucional-i/` | 41 | Lectures, case sheets & `atlas-constitucional.html` |
| Direito Latino-americano | `courses/direito-latino-americano/` | 12 | Bilingual primary sources (`DIR03057`) |
| Metodologia Jurídica | `courses/metodologia-juridica/` | 19 | House bar (55 min median, ~8 figures/lesson) |
| Processo Civil I | `courses/processo-civil-i/` | 32 | Full 24-lesson rebuild (`#563`) |
| Teoria do Delito | `courses/teoria-do-delito/` | 43 | 15 study units, doctrinal supplements & study guides |
| Teoria Geral dos Contratos | `courses/teoria-geral-dos-contratos/` | 31 | Being rebuilt on Gen 5 · The Builder |

Source PDFs and books are private and never distributed in this repository.

## Features
- **Reading-Width line (`#565`):** On desktop lessons, hover near a paragraph edge and drag the solid orange line (540–820px centered, light snap to the 120px/24px drafting grid, double-click to reset).
- **Backstage (Blueprints):** Every sheet has a Prussian-blue blueprint back (`backstage/`). Flip any page with the bottom-right dog-eared corner or `⌘⇧K`; open from the home grid's 4-cell clockwise cut or `⌃⌘B`; quick-jump anywhere inside Backstage with `⌘K`.

## Build & checks
```sh
python3 tools/build_backstage.py   # rebuild Backstage blueprints straight from live courses/ HTML
python3 tools/offline_build.py     # update injected scripts, offline-manifest.json, offline-size.json
sh tools/check_all.sh              # regenerate fronts, verify links, floors, JS syntax, offline build
```
See [tools/README.md](tools/README.md) for the tool index. Agent rules live in [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md), and [GEMINI.md](GEMINI.md).
