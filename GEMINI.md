# GEMINI.md — `geometor/hilbert`

## Purpose

`geometor/hilbert` (`geometor-hilbert`) is the scholarly **Digital Scriptorium Book Codex** and metamathematical concordance repository for **David Hilbert's *Grundlagen der Geometrie* (*The Foundations of Geometry*, 1899 / 1902)** within the GEOMETOR ecosystem.

## Architectural Principles

1. **Primary-Source 1899 Archival Witness (`102` 300-DPI Paper Scans)**:
   * All **102 scans** (`0001.png`–`0102.png`: 92 content folios + 10 non-content leaves) of the June 1899 B. G. Teubner *Festschrift* (*editio princeps*, Internet Archive `grundlagendergeo00hilb`, Wellesley College Library copy of Helen A. Merrill, Göttingen, May 1902) live under `resources/grundlagen/folios/` with multimodal philological logs (`<NNNN>.notes.rst`), `folio_map.json`, and `structure_map.json`.
   * **52 Calibrated 1899 `.euclid-graphic` Vector Diagrams**: All 50 numbered figures (`Fig. 1`–`Fig. 50`) plus 2 unnumbered diagrams (`0039.g1` Streckenaddition, `0056.g1` Satz 32 Desargues) are cropped (`<NNNN>.g<k>.png`) and calibrated as 5-layer mathematical vector SVGs (`<NNNN>.g<k>.svg`, `publish_png: false`) directly from the 1899 paper scans. The B. G. Teubner publisher monogram (`0005.g1.png`, `publish_png: true, invert_png: true`) renders as an inverted white-on-black archival plate on `title-de.rst`.
2. **Synchronized 5-Track Book Codex (`:layout: book`)**:
   * Every treatise unit (`introduction`, `chapter_01/sec_01`..`chapter_07/sec_39`, `conclusion`, plus the authentic 1899 printed *Inhalt* at `contents/`) provides synchronized tracks:
     1. `index.rst` — **GEOMETOR semantic English translation** (`resources/grundlagen/en/`), freshly translated from the 1899 German witness in Hilbert's direct voice, wired with `:g:`, `:math:`, `:term:`, `:person:`, `:cite:`, and canonical `euclid:` InterSphinx links.
     2. `de.rst` — **1899 B. G. Teubner German witness** (`resources/grundlagen/de/`).
     3. `townsend.rst` — **E. J. Townsend (1902 Open Court) historical companion translation** (`resources/grundlagen/townsend/`), preserving his 1902 Preface, 1900 completeness remark, Dehn's theorems, and 1902 Lie-group Appendix.
     4. `summary.rst` — **Structural synopsis** (`resources/grundlagen/summaries/`).
     5. `notes.rst` — **Philological & metamathematical commentary** (`resources/grundlagen/notes/`) + deterministic GitHub archival folio provenance table.
3. **Deterministic Source-First Assembly (`publish assemble`)**:
   * `src/geometor/hilbert/assemble.py` compiles 100% of `docsrc/grundlagen/`—including all **8 declarative `.. collection::` container pages** (Book Root + Chapters I–VII from `structure_map.json["collections"]`), `title-de.rst`, all 42 treatise units, 52 calibrated SVGs, and footer `:folios:` metadata—directly from `resources/grundlagen/`.
   * `publish assemble` is intentionally kept separate from `publish build`.
4. **3-Way Scholarly Apparatus & Cross-Repository Concordance**:
   * Root apparatus lives under `docsrc/bibliography/`, `docsrc/sources/`, and `docsrc/concordance/`, paired with `docsrc/grundlagen/concordance.rst`, `glossary.rst`, and `people/`. Every Euclidean citation links via verified InterSphinx targets to `geometor/euclid`.

## Key Workflows

* **Assemble Codex + Collections From Source**: `publish assemble --repo /home/phi/PROJECTS/geometor/hilbert`
* **Verify Assembly Idempotence**: `publish assemble --repo /home/phi/PROJECTS/geometor/hilbert --check`
* **Strict Codex & Folio Audits**: `publish audit-book --repo /home/phi/PROJECTS/geometor/hilbert --strict` and `publish folio-links --repo /home/phi/PROJECTS/geometor/hilbert`
* **Lint & Test (Offline Python 3.13)**: `ruff check --no-cache src tests` and `/home/phi/PROJECTS/geometor/.venv/bin/pytest tests`
* **Build Sphinx Documentation**: `publish build --clean --repo /home/phi/PROJECTS/geometor/hilbert`
