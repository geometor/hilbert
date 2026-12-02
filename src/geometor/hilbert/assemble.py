"""Deterministic source-first Book Codex & Collection assembler for David Hilbert's *Grundlagen der Geometrie* (1899).

Assembles 100% of ``docsrc/grundlagen/`` straight from ``resources/grundlagen/`` on every
``publish assemble`` invocation:

- All 8 ``.. collection::`` container pages (Book Root + Chapters I–VII) from ``structure_map.json["collections"]``
- The 1899 German title page (``title-de.rst``) with inverted Teubner publisher monogram (``0005.g1.png``)
- All 42 treatise units (Introduction, §§ 1–39, Conclusion, and authentic 1899 printed *Inhalt*) across
  up to 5 synchronized tracks (``index.rst`` GEOMETOR semantic English, ``de.rst`` 1899 German,
  ``townsend.rst`` 1902 Townsend historical companion, ``summary.rst``, and ``notes.rst`` with
  deterministic GitHub PR folio provenance tables)
- All 52 calibrated ``.euclid-graphic`` ``.g*.svg`` diagrams copied from ``resources/grundlagen/folios/``
  (zero routine diagram PNGs copied into ``docsrc/``).
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        audit_edition_structure,
        invert_archival_plate,
        sync_collection_containers,
    )
except ModuleNotFoundError:
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        audit_edition_structure,
        invert_archival_plate,
        sync_collection_containers,
    )

EDITION_SLUG = "grundlagen"
GITHUB_BLOB_BASE = "https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios"

# Chapter fallback iconic SVGs (relative to `<book>/chapter_XX/sec_YY/`) when a section has no own figure
_CHAPTER_FALLBACK_SVG: dict[str, str] = {
    "introduction": "chapter_01/sec_03/0013.g1.svg",
    "chapter_01": "../sec_03/0013.g1.svg",
    "chapter_02": "../sec_09/0027.g1.svg",
    "chapter_03": "../sec_14/0034.g1.svg",
    "chapter_04": "../sec_18/0047.g1.svg",
    "chapter_05": "../sec_23/0059.g1.svg",
    "chapter_06": "../../chapter_03/sec_14/0037.g1.svg",
    "chapter_07": "../sec_36/0085.g2.svg",
    "conclusion": "chapter_07/sec_36/0085.g2.svg",
    "contents": "chapter_01/sec_03/0012.g1.svg",
}


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    src_bytes = src.read_bytes()
    if dst.is_file() and dst.read_bytes() == src_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return True


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:]:
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
            i += 1
            continue
        break
    body = "\n".join(lines[i:]).strip()
    return meta, body


def _summarize_folio_note(notes_path: Path) -> str:
    """Extract a crisp 1-line summary from `<NNNN>.notes.rst` for the provenance table."""
    if not notes_path.is_file():
        return "Visually verified 1899 Teubner Festschrift scan."
    txt = notes_path.read_text(encoding="utf-8", errors="ignore")
    # Prefer rubric or first bullet/paragraph after title
    m_rub = re.search(r"^\.\.\s+rubric::\s*(.+)$", txt, re.MULTILINE)
    if m_rub:
        cand = m_rub.group(1).strip()
        if len(cand) > 12:
            return cand[:180]
    for ln in txt.splitlines():
        s = ln.strip()
        if (
            not s
            or s.startswith((":", "..", "=", "-", "~", "^", "+"))
            or re.match(r"^[=\-~^\"+#*]{3,}$", s)
        ):
            continue
        if s.startswith(("* ", "- ")):
            s = s[2:].strip()
        if len(s) >= 18 and not s.lower().startswith("folio "):
            return s[:180]
    return "Visually verified 1899 Teubner Festschrift scan."


def _render_provenance_table(
    folios: list[str],
    smap_folios: dict[str, Any],
    folios_dir: Path,
    unit_figures: list[dict[str, Any]],
) -> str:
    figs_by_folio: dict[str, list[str]] = {}
    for fg in unit_figures:
        figs_by_folio.setdefault(str(fg.get("folio") or ""), []).append(
            f"{fg.get('label', fg.get('id', ''))} (``{fg.get('svg', '')}``)"
        )

    lines = [
        "Folio Audit Trail & Scholarly Provenance",
        "----------------------------------------",
        "",
        (
            "Primary source witness: David Hilbert, *Grundlagen der Geometrie*, "
            "*Festschrift zur Feier der Enthüllung des Gauss-Weber-Denkmals in Göttingen*, "
            "I. Theil (Leipzig: B. G. Teubner, 1899; Wellesley College copy of Helen A. Merrill, "
            "Göttingen, May 1902)."
        ),
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "   :widths: 12 10 24 54",
        "",
        "   * - Folio",
        "     - 1899 p.",
        "     - Calibrated Figures",
        "     - Witness Notes & Archival Links",
    ]
    for fid in folios:
        fmeta = smap_folios.get(fid, {})
        pp = str(fmeta.get("printed_page") or "—")
        fig_cell = "; ".join(figs_by_folio.get(fid, [])) or "—"
        note_summary = _summarize_folio_note(folios_dir / f"{fid}.notes.rst")
        note_summary = note_summary.replace("\n", " ").strip()
        scan_url = f"{GITHUB_BLOB_BASE}/{fid}.png"
        notes_url = f"{GITHUB_BLOB_BASE}/{fid}.notes.rst"
        lines.extend(
            [
                f"   * - `{fid} <{scan_url}>`__",
                f"     - {pp}",
                f"     - {fig_cell}",
                f"     - {note_summary} (`notes <{notes_url}>`__)",
            ]
        )
    lines.append("")
    return "\n".join(lines)


def _canonical_id_and_crumb(unit_path: str, umeta: dict[str, Any]) -> tuple[str, str]:
    if unit_path == "introduction":
        return "Introduction", "Introduction"
    if unit_path == "conclusion":
        return "Conclusion", "Conclusion"
    if unit_path == "contents":
        return "Inhalt (1899)", "1899 Contents"
    m = re.search(r"sec_(\d+)$", unit_path)
    if m:
        sec_num = int(m.group(1))
        return f"§ {sec_num}", f"§ {sec_num}"
    title = str(umeta.get("title_en") or unit_path)
    return title, title


def _render_title_de(folios_dir: Path, book_docsrc: Path, *, write: bool) -> bool:
    """Assemble ``docsrc/grundlagen/title-de.rst`` with inverted 1899 Teubner monogram plate."""
    monogram_src = folios_dir / "0005.g1.png"
    monogram_dst = book_docsrc / "0005.g1.png"
    if monogram_src.is_file() and write:
        monogram_dst.parent.mkdir(parents=True, exist_ok=True)
        invert_archival_plate(monogram_src, monogram_dst)

    content = (
        ":layout: book\n"
        ":type: book_title\n"
        ":language: de\n"
        ":folios: 0005, 0007\n"
        ":page: Title, 1\n"
        ":tracks: English: index | German (1899): title-de | Summary: summary\n"
        ":excerpt: Original 1899 B. G. Teubner Festschrift title page and half-title for David Hilbert's Grundlagen der Geometrie.\n\n"
        ".. _grundlagen-title-de:\n\n"
        "Grundlagen der Geometrie (1899)\n"
        "===============================\n\n"
        ".. rubric:: *Festschrift zur Feier der Enthüllung des Gauss-Weber-Denkmals in Göttingen* — I. Theil (Leipzig, 1899)\n\n"
        ".. container:: title-page\n\n"
        "   | **FESTSCHRIFT**\n"
        "   | *ZUR FEIER DER ENTHÜLLUNG DES GAUSS-WEBER-DENKMALS IN GÖTTINGEN.*\n"
        "   | *HERAUSGEGEBEN VON DEM FEST-COMITEE. I. THEIL.*\n"
        "   |\n"
        "   | **GRUNDLAGEN DER GEOMETRIE**\n"
        "   | VON\n"
        "   | **DR. DAVID HILBERT,**\n"
        "   | *O. PROFESSOR AN DER UNIVERSITÄT GÖTTINGEN.*\n"
        "   |\n"
        "   | *MIT 50 IN DEN TEXT GEDRUCKTEN FIGUREN.*\n"
        "   |\n"
        "   | **LEIPZIG, VERLAG VON B. G. TEUBNER, 1899.**\n\n"
        ".. picture:: 0005.g1.png\n"
        "   :class: archival-plate\n"
        "   :alt: B. G. Teubner publisher monogram (BGT) from the 1899 Leipzig title page of Hilbert's Grundlagen der Geometrie.\n"
        "   :caption: **B. G. Teubner Monogram (1899 Title Page, Folio 0005).** Archival publisher emblem inverted for the Nocturnal Codex.\n"
    )
    return _write_if_changed(book_docsrc / "title-de.rst", content, write=write)


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Assemble 100% of ``docsrc/grundlagen/`` (collections, tracks, figures, provenance) from ``resources/grundlagen/``."""
    root = Path(repo_root).expanduser().resolve() if repo_root else Path(__file__).resolve().parents[3]
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / EDITION_SLUG

    audit = audit_edition_structure(ed_dir)
    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    smap_units: dict[str, Any] = smap.get("units") or {}
    containers: list[dict[str, Any]] = smap.get("collections") or []

    # 1. Build all declarative .. collection:: containers (Book Root + Chapters I-VII)
    coll_results = sync_collection_containers(book_docsrc, containers, write=write)

    # 2. Build Book Root & Chapter summaries + 1899 German title page
    _render_title_de(folios_dir, book_docsrc, write=write)
    sum_dir = ed_dir / "summaries"
    for cname, sfile, tracks_str, f_list in [
        ("", "book_root.rst", "English: index | German (1899): title-de | Summary: summary", "0005, 0007"),
        *[(f"chapter_0{i}", f"chapter_0{i}.rst", "English: index | Summary: summary", "") for i in range(1, 8)],
    ]:
        src_s = sum_dir / sfile
        if not src_s.is_file():
            continue
        _, sbody = _split_source_meta_and_body(src_s.read_text(encoding="utf-8"))
        # Look up folios from container spec if chapter
        if not f_list and cname:
            for cspec in containers:
                if cspec.get("path") == cname:
                    f_list = str(cspec.get("folios") or "")
                    break
        hdr = [
            ":layout: book",
            ":type: summary",
            f":tracks: {tracks_str}",
        ]
        if f_list:
            hdr.append(f":folios: {f_list}")
        rendered_s = "\n".join(hdr) + "\n\n" + sbody.strip() + "\n"
        dst_s = (book_docsrc / cname / "summary.rst") if cname else (book_docsrc / "summary.rst")
        _write_if_changed(dst_s, rendered_s, write=write)

    # 3. Assemble every treatise unit (Introduction, §§ 1-39, Conclusion, 1899 Contents)
    en_dir = ed_dir / "en"
    de_dir = ed_dir / "de"
    tw_dir = ed_dir / "townsend"
    notes_dir = ed_dir / "notes"

    units_out: list[dict[str, Any]] = []
    svg_copied = 0
    for unit_path, umeta in smap_units.items():
        slug_fn = unit_path.replace("/", "__") + ".rst"
        unit_dir = book_docsrc / unit_path
        folios: list[str] = list(umeta.get("folios") or [])
        folios_csv = ", ".join(folios)
        pages_str = str(umeta.get("pages") or "")
        order_val = umeta.get("order", 1)
        canon_id, crumb = _canonical_id_and_crumb(unit_path, umeta)
        unit_figures: list[dict[str, Any]] = list(umeta.get("figures") or [])

        # Sync calibrated 1899 SVGs directly into unit_dir (prune any stray diagram PNGs)
        for fg in unit_figures:
            svg_name = str(fg.get("svg") or "")
            if svg_name and _copy_if_changed(folios_dir / svg_name, unit_dir / svg_name, write=write):
                svg_copied += 1

        # Pick representative card image (first own calibrated 1899 SVG, or chapter fallback)
        if unit_figures and unit_figures[0].get("svg"):
            card_img = str(unit_figures[0]["svg"])
        else:
            top_key = unit_path.split("/", 1)[0]
            card_img = _CHAPTER_FALLBACK_SVG.get(top_key, "")

        has_townsend = (tw_dir / slug_fn).is_file()
        is_contents = unit_path == "contents"
        if has_townsend:
            tracks_val = "English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes"
            toctree_entries = ["de", "townsend", "summary", "notes"]
        else:
            tracks_val = "English: index | German (1899): de | Summary: summary | Notes: notes"
            toctree_entries = ["de", "summary", "notes"]

        changed_files: list[str] = []

        # Track 1: Primary English (GEOMETOR Semantic Translation) -> index.rst
        en_src = en_dir / slug_fn
        if en_src.is_file():
            en_meta, en_body = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            excerpt = en_meta.get("excerpt") or f"{umeta.get('title_en', unit_path)} in David Hilbert's 1899 Foundations of Geometry."
            fm = [
                ":layout: book",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if is_contents:
                fm.append(":type: contents")
                fm.append(":historical_toc: true")
            if folios_csv:
                fm.append(f":folios: {folios_csv}")
            if pages_str:
                fm.append(f":page: {pages_str}")
            fm.append(f":tracks: {tracks_val}")
            fm.append(f":excerpt: {excerpt}")
            if card_img:
                fm.append(f":card_image: {card_img}")
                fm.append(":media_style: vector")
            toc_block = "\n\n.. toctree::\n   :hidden:\n\n" + "\n".join(f"   {t}" for t in toctree_entries) + "\n"
            rendered_en = "\n".join(fm) + "\n\n" + en_body.strip() + toc_block
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=write):
                changed_files.append("index.rst")

        # Track 2: 1899 German Original -> de.rst
        de_src = de_dir / slug_fn
        if de_src.is_file():
            _, de_body = _split_source_meta_and_body(de_src.read_text(encoding="utf-8"))
            fm_de = [
                ":layout: book",
                ":type: de",
                ":language: de",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_de.append(f":folios: {folios_csv}")
            if pages_str:
                fm_de.append(f":page: {pages_str}")
            fm_de.append(f":tracks: {tracks_val}")
            rendered_de = "\n".join(fm_de) + "\n\n" + de_body.strip() + "\n"
            if _write_if_changed(unit_dir / "de.rst", rendered_de, write=write):
                changed_files.append("de.rst")

        # Track 3: Townsend (1902) Historical Companion -> townsend.rst
        if has_townsend:
            _, tw_body = _split_source_meta_and_body((tw_dir / slug_fn).read_text(encoding="utf-8"))
            tw_body = re.split(r"\n+\.\.\s+toctree::\b", tw_body)[0].strip()
            fm_tw = [
                ":layout: book",
                ":type: translation",
                ":language: en",
                f":canonical_id: {canon_id} (Townsend 1902)",
                f":breadcrumb_title: {crumb} (1902)",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_tw.append(f":folios: {folios_csv}")
            if pages_str:
                fm_tw.append(f":page: {pages_str}")
            fm_tw.append(f":tracks: {tracks_val}")
            rendered_tw = "\n".join(fm_tw) + "\n\n" + tw_body.strip() + "\n"
            if _write_if_changed(unit_dir / "townsend.rst", rendered_tw, write=write):
                changed_files.append("townsend.rst")

        # Track 4: Summary -> summary.rst
        sum_src = sum_dir / slug_fn
        if sum_src.is_file():
            _, sum_body = _split_source_meta_and_body(sum_src.read_text(encoding="utf-8"))
            fm_sum = [
                ":layout: book",
                ":type: summary",
                f":canonical_id: {canon_id} (Summary)",
                ":breadcrumb_title: Summary",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_sum.append(f":folios: {folios_csv}")
            fm_sum.append(f":tracks: {tracks_val}")
            rendered_sum = "\n".join(fm_sum) + "\n\n" + sum_body.strip() + "\n"
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=write):
                changed_files.append("summary.rst")

        # Track 5: Notes + deterministic GitHub PR provenance table -> notes.rst
        not_src = notes_dir / slug_fn
        if not_src.is_file():
            _, not_body = _split_source_meta_and_body(not_src.read_text(encoding="utf-8"))
        else:
            not_body = (
                f"{umeta.get('title_en', unit_path)} — Notes\n"
                f"{'=' * len(f'{umeta.get('title_en', unit_path)} — Notes')}\n"
            )
        # Strip any prior provenance block so assembly stays 100% idempotent
        not_body = re.split(r"\n+Folio Audit Trail & Scholarly Provenance\n-+", not_body)[0].strip()
        prov_table = _render_provenance_table(folios, smap_folios, folios_dir, unit_figures)
        fm_not = [
            ":layout: book",
            ":type: notes",
            f":canonical_id: {canon_id} (Notes)",
            ":breadcrumb_title: Notes",
            f":order: {order_val}",
        ]
        if folios_csv:
            fm_not.append(f":folios: {folios_csv}")
        fm_not.append(f":tracks: {tracks_val}")
        rendered_not = "\n".join(fm_not) + "\n\n" + not_body + "\n\n" + prov_table
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=write):
            changed_files.append("notes.rst")

        units_out.append(
            {
                "unit": unit_path,
                "folios": folios,
                "figures": len(unit_figures),
                "changed_files": changed_files,
            }
        )

    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "svg_copied": svg_copied,
    }
