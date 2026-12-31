# Ordenações Filipinas

A print-craft, offline-capable study collection for UFRGS Law School — built as a warm paper drafting sheet, with hand-coded diagrams, verified verbatim quotations, and a hidden Blueprint Backstage explaining how it all works.

Live: [benecles.dev](https://benecles.dev/)

## What this is

Most study sites dump lecture notes into plain walls of text. **Ordenações Filipinas** turns an entire semester's syllabus, textbooks, statutes, slides, and court decisions into standalone, illustrated, encyclopedic lesson pages that read like carefully typeset books — and still work cleanly offline, on a phone, in night mode, and without JavaScript.

## How lessons are built (Gen 5)

Courses built on **Gen 5** go through a five-stage pipeline:

1. **Sources & Syllabus** — Audit every *Básica* and *Complementar* item against local disk, Google Drive, and official compiled statutes (Planalto), quarantining past exams so writers never teach from answer keys. Scanned PDFs run through local Apple Vision OCR (`ocr.py`), which auto-splits two-page spreads and extracts clean Portuguese/Spanish text without burning AI tokens.
2. **Shelf & Plan** — Convert every source into clean, indexed plain text with detected printed page numbers, edition priority, duplicate folding, and health scores — at zero AI tokens. One planning pass maps the syllabus into ordered lessons and assigned book sections.
3. **Write & Quote** — One continuous writer reads the assigned real book pages and drafts the lesson in Brazilian Portuguese. **The model never types a book's quotation:** it leaves pointers, and deterministic code (`quote.py`) splices the exact words and printed page straight from the source file — failing hard if a passage cannot be verified.
4. **Draw** — A dedicated visual pass designs hand-coded inline SVG diagrams tied directly to the legal mechanism (timelines, burden flows, statutory structures, worked cases — never decorative icons), alongside a blind reader pass inspecting rendered screenshots.
5. **Verify & Ship** — Automated link, anchor, anatomy, and course-front checks run in CI, plus visual verification across desktop, mobile, and night mode before anything goes live.

*(Foreign-language primary sources — Spanish, English, French, Italian — stay in the original on the shelf: writers teach their ideas in Portuguese with author and page attribution while keeping verbatim pull-quotes in Portuguese.)*

When new books or newer editions arrive after a course is already built, a zero-token diff flags exactly which lessons are affected so updates can be scoped surgically instead of rebuilding from scratch.

## Courses

| Course | Status | Live pages | Notes |
| --- | --- | --- | --- |
| **Teoria Geral dos Contratos** (`DIR02023`) | **Gen 5 · Live** | 23 lessons (28 pages) | Full Gen 5 build with dedicated diagram pass and reading times |
| **Direito Constitucional I** | Legacy (Gen 1–4) | 37 lessons (41 pages) | Live guide; 1 Gen 5 prototype prepared |
| **Metodologia Jurídica** | Legacy (Gen 1–4) | 15 lessons (19 pages) | Live house-craft benchmark; 1 Gen 5 prototype prepared |
| **Processo Civil I** (`DIR02002`) | Legacy (Gen 1–4) | 24 lessons (28 pages) | Full Gen 1–4 rebuild; awaiting Gen 5 |
| **Controle de Constitucionalidade** (`DIR03027`) | Legacy (Gen 1–4) | 21 lessons (23 pages) | Awaiting Gen 5 (syllabus & statutes ready) |
| **Teoria do Delito** (`DIR01199`) | Legacy (Gen 1–4) | 43 pages | Study units + supplements; awaiting Gen 5 |
| **Direito Latino-americano** (`DIR03057`) | Legacy (Gen 1–4) | 9 lessons (12 pages) | Bilingual primary sources; awaiting Gen 5 |

## Reader features

- **Semantic drafting marks** — blue highlights mark operative rules and holdings; terracotta marks express exceptions, bars, and limits.
- **Draggable reading-width rule** — drag the vertical edge on desktop lessons to adjust measure (540–820 px) with gentle grid snapping; double-click to reset.
- **Study deck & offline support** — instant client-side search (`⌘K`), keyboard navigation, progress tracking, night mode, and offline caching.
- **The Backstage Blueprint (Easter egg)** — press **`⌘⇧K`** on any page (or click the corner flip) to turn the sheet over to the live architecture board, five-stage pipeline blueprints, design dictionary, and searchable Figure X-Ray.

## Repository layout

- `courses/` — standalone HTML course guides, fronts, and lesson pages.
- `assets/` — shared drafting-grid stylesheets (`course.css`, `front.css`), search/study deck, and sheet-flip scripts.
- `backstage/` — generated Blueprint Board, pipeline stage pages, chronicle, and Figure X-Ray.
- `tools/` — static course-front builder (`tools/fronts/`), Backstage generator (`tools/build_backstage.py`), anchor/anatomy checks (`tools/check_all.sh`), and offline manifest builder.
- `experiments/` — archived design studies and earlier prototypes.

**Sources & privacy:** Copyrighted textbooks, slides, PDFs, and private build state stay outside this public repository; only the finished static site, design system, and public tooling live here.

## Local preview & checks

```bash
python3 -m http.server 8000     # preview locally at http://localhost:8000/
bash tools/check_all.sh         # run front, link, shell, anchor, and anatomy checks
python3 tools/build_backstage.py # regenerate backstage/ from live courses/
```
