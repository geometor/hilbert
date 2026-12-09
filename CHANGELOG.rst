=========
changelog
=========


0.2.2 (2026-12-08)
------------------

- **changed**: Separated chapter/section subtitles into first-class ``:subtitle:`` frontmatter and eliminated repeated heading/rubric leads across reading tracks.
- **fixed**: Scrubbed residual reading-track folio leaks in ``resources/grundlagen/en/`` (``chapter_06__sec_33``, ``chapter_07__sec_38``), verified ``publish assemble --check`` with zero diffs and clean HTML + EPUB 3.

0.2.1 (2026-12-03)
------------------

- **Full Page-by-Page Diplomatic Folio Transcriptions (`0005`–`0098`) & Folio-Compiled Assembly**: Replaced all 86 metadata/figure stub ``<NNNN>.rst`` files inside ``resources/grundlagen/folios/`` with full verbatim 1899 B. G. Teubner diplomatic German page transcriptions (averaging ~2.2 KB/folio, with 32 mid-page ``.. unit-break::`` boundaries, folio-scoped footnotes, and all 52 calibrated SVG embeds) so every folio renders complete text alongside its scan and graphics in ``publish folio``. Switched ``src/geometor/hilbert/assemble.py`` to compile every unit's ``de.rst`` directly from ``folios/<NNNN>.rst`` via ``assemble_unit_folios()`` and retired the redundant ``resources/grundlagen/de/`` directory (``0`` stub folios under ``publish v0.12.6``).

0.2.0 (2026-12-01)
------------------

- **1899 Archival Scan Witness & 52 Calibrated Vector Diagrams**: Ingested all 102 300-DPI paper scans (92 content + 10 non-content leaves) of David Hilbert's June 1899 B. G. Teubner *Festschrift* (*editio princeps*, Wellesley College copy of Helen A. Merrill, Göttingen, May 1902), audited every content folio visually into ``<NNNN>.notes.rst``, calibrated all 52 original 1899 geometric figures (Figs. 1–50 plus 2 unnumbered diagrams) as interactive 5-layer ``.euclid-graphic`` vector SVGs, and inverted the 1899 B. G. Teubner publisher monogram (``0005.g1.png``) on ``title-de.rst``.
- **GEOMETOR Semantic English Primary Track + Townsend (1902) Companion Track**: Authored a fresh GEOMETOR semantic English translation directly from the 1899 German witness across all 42 treatise units (Introduction, ``§§ 1–39``, Conclusion, and authentic 1899 printed *Inhalt*) with 1,209 verified ``:g:`` figure bindings and 416+ validated ``geometor/euclid`` InterSphinx links, while preserving E. J. Townsend's 1902 Open Court translation (including his Preface, 1900 completeness remark, Dehn's theorems, and 1902 Lie-group Appendix) on the companion ``townsend.rst`` track.
- **Deterministic Source-First Codex & Collection Assembly**: Implemented ``geometor.hilbert.assemble`` compiling 100% of ``docsrc/grundlagen/``—including all 8 declarative ``.. collection::`` container pages (Book Root + Chapters I–VII), 5 synchronized tracks, footer-only ``:folios:`` badges, calibrated SVGs, and GitHub archival provenance tables—straight from ``resources/grundlagen/`` via ``publish assemble``.

0.1.5 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.4 (2026-11-15)
------------------

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2 (2026-11-14)
------------------

- Standardized Book Title Page, top-level header navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author and Translator profiles in People, and English structural terminology.

0.1.1 (2026-11-13)
------------------

* Resolve 100% of marginal ``.. folio::`` source links (83 directives) to primary witness line anchors in ``ia_grundlagendergeo00hilb_teubner_1899.txt`` via ``publish folio-links``.

0.1.0 (2026-11-11)
------------------

* Archive verbatim public-domain primary witnesses in ``resources/grundlagen/sources/`` with SHA-256 verification (``sources_manifest.json``): Hilbert's 1899 B. G. Teubner *Festschrift* German first edition (Internet Archive ``grundlagendergeo00hilb``) and E. J. Townsend's 1902 Open Court English translation (Project Gutenberg ``#17384``).
* Implement ``geometor.hilbert`` Python package (``concordance``, ``chapters_meta``, ``parser_en``, ``parser_de``, ``compile_codex``) targeting Python ``>=3.13``.
* Generate complete 9-unit × 4-track synchronized Book Codex (``English · Deutsch · Summary · Notes``) covering Preface, Epigraph, Introduction, ``§§ 1–39``, all 5 axiom groups, ``Theorems 1–44``, Conclusion, and 1902 Appendix on transformation groups.
* Build 11 calibrated theme-adaptive ``.euclid-graphic`` SVG diagrams via ``scripts/build_figures.py``.
* Curate Master Euclid–Hoenen–Hilbert–Pappus Concordance (``concordance.json`` / ``concordance.rst``), Bibliography (33 works), Index of Persons (47 entries), and Bilingual Mathematical Glossary (34 terms) with offline intersphinx links across ``euclid``, ``elements``, ``hoenen``, and ``pappus``.
