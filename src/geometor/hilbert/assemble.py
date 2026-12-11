"""Deterministic source-first Book Codex assembler for Hilbert's *Grundlagen der Geometrie* (1899).

Assembles 100% of ``docsrc/grundlagen/`` directly from ``resources/grundlagen/`` on every
``publish assemble`` invocation:

- All 8 ``.. collection::`` container pages (Book Root + Chapters I–VII) from
  ``structure_map.json["collections"]``
- The 1899 German title page (``title-de.rst``) with inverted Teubner monogram (``0005.g1.png``)
- All 42 treatise units (Introduction, §§ 1–39, Conclusion, and authentic 1899 printed *Inhalt*)
  across up to 5 synchronized tracks: ``index.rst`` (GEOMETOR semantic English), ``de.rst``
  (verbatim 1899 German compiled straight from ``folios/0009.rst``–``0098.rst`` via
  ``assemble_unit_folios`` with ``.. unit-break::`` splitting and cross-folio hyphenation healing),
  ``townsend.rst`` (1902 Townsend historical companion), ``summary.rst``, and ``notes.rst``
  (with deterministic GitHub folio provenance tables)
- All 52 calibrated ``.euclid-graphic`` ``.g*.svg`` diagrams copied from
  ``resources/grundlagen/folios/`` (zero routine diagram PNGs copied into ``docsrc/``).
"""

from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )
except ModuleNotFoundError:
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )

EDITION_SLUG = "grundlagen"
GITHUB_BLOB_BASE = "https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios"
_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")

__all__ = ["EDITION_SLUG", "assemble_edition"]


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


def _invert_plate_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    with tempfile.TemporaryDirectory() as td:
        tmp_out = Path(td) / dst.name
        invert_archival_plate(src, tmp_out)
        new_bytes = tmp_out.read_bytes()
    if dst.is_file() and dst.read_bytes() == new_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(new_bytes)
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


def _demote_top_headings(blocks: list[str]) -> list[str]:
    """Demote ``===`` title underlines inside folio bodies to ``---`` beneath the unit title."""
    out: list[str] = []
    for blk in blocks:
        lines = blk.splitlines()
        if len(lines) == 2 and re.fullmatch(r"={3,}", lines[1].strip()):
            out.append(f"{lines[0]}\n{'-' * len(lines[1].strip())}")
        elif (
            len(lines) == 3
            and re.fullmatch(r"={3,}", lines[0].strip())
            and re.fullmatch(r"={3,}", lines[2].strip())
        ):
            out.append(f"{lines[1]}\n{'-' * max(3, len(lines[1].strip()))}")
        else:
            out.append(blk)
    return out


def _normalize_unit_key(raw: str) -> str:
    prefix = f"{EDITION_SLUG}/"
    return raw.removeprefix(prefix)


def _split_section_title(raw_title: str) -> tuple[str, str]:
    """Split jammed ``§ N. Subtitle`` or ``§ N: Subtitle`` into heading and subtitle."""
    s = " ".join((raw_title or "").splitlines()).strip()
    m = re.match(r"^(§+\s*\d+(?:\.\d+)?)\s*[:.]\s*(.+)$", s)
    if m:
        return (m.group(1).strip(), m.group(2).strip())
    return (s, "")


_SATZ_PARA_RE = re.compile(r"^(?:\*\*)?Satz\s+(\d+)\b")


def _de_section_anchor(unit_path: str) -> str | None:
    if unit_path == "introduction":
        return "grundlagen-de-s0"
    if unit_path == "conclusion":
        return "grundlagen-de-s40"
    m = re.search(r"sec_(\d+)$", unit_path)
    if m:
        return f"grundlagen-de-s{int(m.group(1))}"
    return None


def _inject_de_anchors(unit_path: str, de_body: str) -> str:
    """Inject canonical section (``grundlagen-de-sN``) and theorem (``grundlagen-de-thm-N``) anchors."""
    seen_thms: set[int] = set()
    out_blocks: list[str] = []
    for blk in re.split(r"\n{2,}", de_body.strip()):
        m = _SATZ_PARA_RE.match(blk.strip())
        if m:
            thm_num = int(m.group(1))
            if 1 <= thm_num <= 44 and thm_num not in seen_thms:
                seen_thms.add(thm_num)
                anchor_blk = f".. _grundlagen-de-thm-{thm_num}:"
                # Never wedge an anchor between ``.. enunciation::`` / ``.. assertion::`` and its indented body.
                if blk[:1].isspace() and out_blocks:
                    insert_idx = len(out_blocks)
                    while insert_idx > 0:
                        prev = out_blocks[insert_idx - 1]
                        prev_first = prev.lstrip().splitlines()[0] if prev.strip() else ""
                        if prev_first.startswith((".. enunciation::", ".. assertion::")):
                            insert_idx -= 1
                            break
                        if prev[:1].isspace():
                            insert_idx -= 1
                            continue
                        break
                    out_blocks.insert(insert_idx, anchor_blk)
                else:
                    out_blocks.append(anchor_blk)
        out_blocks.append(blk)
    body = "\n\n".join(out_blocks)
    sec_anchor = _de_section_anchor(unit_path)
    if sec_anchor and f".. _{sec_anchor}:" not in body:
        body = f".. _{sec_anchor}:\n\n{body}"
    return body


def _route_footnotes(
    segments: list[tuple[str, list[str]]],
    footnote_blocks: list[str],
) -> list[list[str]]:
    """Assign each folio footnote block to the segment that references its ``[#label]_``."""
    routed: list[list[str]] = [[] for _ in segments]
    if not footnote_blocks or not segments:
        return routed
    seg_texts = ["\n\n".join(blks) for _, blks in segments]
    for fn in footnote_blocks:
        m_lbl = re.match(r"^\.\.\s+\[(#[^\]]+)\]", fn.strip())
        placed = False
        if m_lbl:
            ref_tok = f"[{m_lbl.group(1)}]_"
            for idx, txt in enumerate(seg_texts):
                if ref_tok in txt:
                    routed[idx].append(fn)
                    placed = True
                    break
        if not placed:
            routed[-1].append(fn)
    return routed


def _partition_folios_by_unit(
    folios_dir: Path,
    smap_folios: dict[str, Any],
) -> dict[str, list[FolioRecord]]:
    """Parse ``0009.rst``–``0098.rst`` and split mid-folio ``.. unit-break::`` segments."""
    by_unit: dict[str, list[FolioRecord]] = {}
    for fid in sorted(smap_folios.keys()):
        fmeta = smap_folios[fid]
        kind = str(fmeta.get("kind") or "body")
        if kind in ("blank", "archive_boilerplate", "title_page", "frontmatter"):
            continue
        rst_path = folios_dir / f"{fid}.rst"
        if not rst_path.is_file():
            continue
        rec = parse_folio_rst(rst_path, structure_entry=fmeta)
        current_unit = _normalize_unit_key(str(rec.unit or fmeta.get("unit") or ""))
        if not current_unit or current_unit in ("title-de", "half-title"):
            continue
        segments: list[tuple[str, list[str]]] = []
        buf: list[str] = []
        for blk in rec.body_blocks:
            m_brk = _UNIT_BREAK_RE.match(blk.strip())
            if m_brk:
                if buf:
                    segments.append((current_unit, buf))
                    buf = []
                current_unit = _normalize_unit_key(m_brk.group(1))
            else:
                buf.append(blk)
        if buf:
            segments.append((current_unit, buf))

        routed_fns = _route_footnotes(segments, rec.footnote_blocks)
        for seg_idx, (ukey, seg_blocks) in enumerate(segments):
            seg_rec = replace(
                rec,
                unit=ukey,
                body_blocks=_demote_top_headings(seg_blocks),
                footnote_blocks=routed_fns[seg_idx],
            )
            by_unit.setdefault(ukey, []).append(seg_rec)
    return by_unit


def _summarize_folio_note(notes_path: Path) -> str:
    """Extract a crisp 1-line summary from ``<NNNN>.notes.rst`` for the provenance table."""
    if not notes_path.is_file():
        return "Visually verified 1899 Teubner Festschrift scan."
    txt = notes_path.read_text(encoding="utf-8", errors="ignore")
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
        rst_url = f"{GITHUB_BLOB_BASE}/{fid}.rst"
        notes_url = f"{GITHUB_BLOB_BASE}/{fid}.notes.rst"
        lines.extend(
            [
                f"   * - `{fid} <{scan_url}>`__",
                f"     - {pp}",
                f"     - {fig_cell}",
                f"     - {note_summary} (`folio <{rst_url}>`__ · `notes <{notes_url}>`__)",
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


def _render_title_de(folios_dir: Path, book_docsrc: Path, *, write: bool) -> list[str]:
    """Assemble ``docsrc/grundlagen/title-de.rst`` with inverted 1899 Teubner monogram plate."""
    changed: list[str] = []
    if _invert_plate_if_changed(
        folios_dir / "0005.g1.png", book_docsrc / "0005.g1.png", write=write
    ):
        changed.append("0005.g1.png")

    content = (
        ":layout: book\n"
        ":type: book_title\n"
        ":language: de\n"
        ":breadcrumb_title: Grundlagen der Geometrie (1899)\n"
        ":folios: 0005, 0007\n"
        ":page: Title, 1\n"
        ":tracks: English: index | German (1899): title-de | Townsend (1902): townsend | Summary: summary\n"
        ":excerpt: Ursprünglicher Leipziger Teubner-Druck der Festschrift zur Feier der Enthüllung des Gauss-Weber-Denkmals in Göttingen (1899).\n\n"
        ".. _grundlagen-title-de:\n\n"
        "Grundlagen der Geometrie (1899)\n"
        "===============================\n\n"
        ".. rubric:: *Festschrift zur Feier der Enthüllung des Gauss-Weber-Denkmals in "
        "Göttingen* — I. Theil (Leipzig, 1899)\n\n"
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
        "   :alt: B. G. Teubner Verlagssignet (BGT) auf dem Titelblatt der Festschrift (Leipzig 1899).\n"
        "   :caption: **Verlagssignet B. G. Teubner (Titelblatt 1899).** Archivplatte.\n\n"
        "----\n\n"
        "Inhalt der Festschrift\n"
        "----------------------\n\n"
        ".. collection::\n"
        "   :sort: order\n"
        "   :track: de\n"
    )
    if _write_if_changed(book_docsrc / "title-de.rst", content, write=write):
        changed.append("title-de.rst")
    return changed


def _parse_death_year(dates: str) -> tuple[int | None, str | None]:
    """Extract numeric ``:death_year:`` and ``:death_label:`` from a lifespan string."""
    s = (dates or "").strip()
    m = re.search(r"(?:–|-|fl\.?)\s*(?:c\.\s*)?(\d{1,4})\s*(AD|BC)?$", s)
    if not m:
        return None, None
    yr = int(m.group(1))
    is_bc = m.group(2) == "BC"
    return (-yr if is_bc else yr), (f"{yr} BC" if is_bc else str(yr))


def _render_person_rst(key: str, item: dict[str, Any]) -> str:
    """Render a deterministic ``docsrc/grundlagen/people/<slug>.rst`` page from JSON."""
    slug = re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")
    title = " ".join(w.capitalize() for w in slug.split("-"))
    name = str(item.get("name") or title)
    dates = str(item.get("dates") or "").strip()
    role = str(item.get("role") or "").strip()
    bio = str(item.get("bio") or "").strip()
    death_yr, death_lbl = _parse_death_year(dates)

    header_parts = [f"**{name}**"]
    plain_parts = [name]
    if dates:
        header_parts.append(f"({dates})")
        plain_parts.append(f"({dates})")
    excerpt = " ".join(plain_parts)
    if role:
        excerpt += f" — {role}"
        rst_header = f"{' '.join(header_parts)} — *{role}*"
    else:
        rst_header = " ".join(header_parts)

    lines = [":type: person", ":layout: book"]
    if death_yr is not None and death_lbl:
        lines.append(f":death_year: {death_yr}")
        lines.append(f":death_label: {death_lbl}")
    if dates:
        lines.append(f":lifespan: {dates}")
    if item.get("site_url"):
        lines.append(f":site_url: {item['site_url']}")
    if item.get("github_url"):
        lines.append(f":github_url: {item['github_url']}")
    lines.append(f":excerpt: {excerpt}")
    lines.extend(["", f".. _person-{slug}:", "", title, "=" * len(title), "", rst_header])
    if bio:
        lines.append(f"   {bio}")
    if item.get("site_url") or item.get("github_url"):
        lines.append("")
        if item.get("site_url"):
            lines.append(f"* **GEOMETOR Website**: `{title} <{item['site_url']}>`_")
        if item.get("github_url"):
            gh = str(item["github_url"])
            lines.append(f"* **GitHub Repository**: `{gh} <{gh}>`_")
    return "\n".join(lines) + "\n"


def _truncate_desc(text: str, limit: int = 220) -> str:
    s = " ".join((text or "").split())
    if len(s) <= limit:
        return s
    cut = s[: limit - 1].rsplit(" ", 1)[0].rstrip(",.;:")
    return f"{cut}…"


def _render_citation_rst(
    key: str,
    item: dict[str, Any],
    *,
    existing_text: str = "",
) -> str:
    """Render a deterministic ``docsrc/bibliography/<slug>.rst`` page from JSON."""
    slug = re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")
    cite_key = slug.replace("-", "_")
    author = str(item.get("author") or "").strip()
    work = str(item.get("work") or key).strip()
    locus = str(item.get("locus") or "").strip()
    year_str = str(item.get("year") or "").strip()
    publisher = str(item.get("publisher") or "").strip()
    note = str(item.get("note") or "").strip()

    # Preserve curated integer sort year / edition_year when present in existing RST
    sort_year = ""
    edition_year = ""
    if existing_text:
        m_y = re.search(r"^:year:\s*(.+)$", existing_text, re.MULTILINE)
        m_ey = re.search(r"^:edition_year:\s*(.+)$", existing_text, re.MULTILINE)
        if m_y:
            sort_year = m_y.group(1).strip()
        if m_ey:
            edition_year = m_ey.group(1).strip()
    if not sort_year:
        yrs = [int(y) for y in re.findall(r"\b(\d{3,4})\b", year_str)]
        is_bc = "BC" in year_str
        if yrs:
            sort_year = str(-yrs[0] if is_bc else yrs[0])
            if len(yrs) > 1 and not edition_year and yrs[-1] != yrs[0]:
                edition_year = str(-yrs[-1] if is_bc else yrs[-1])
        else:
            sort_year = year_str

    pub_parts = [p for p in (locus, publisher, year_str) if p]
    pub_line = ", ".join(pub_parts) + ("." if pub_parts else "")
    desc_src = f"{author} — {work} {pub_line} {note}".strip()
    desc = _truncate_desc(desc_src, limit=215)

    lines = [":type: reference"]
    if author:
        lines.append(f":author: {author}")
    if sort_year:
        lines.append(f":year: {sort_year}")
    if edition_year:
        lines.append(f":edition_year: {edition_year}")
    lines.append(f":citation_key: {cite_key}")
    lines.append(f":description: {desc}")
    lines.extend(["", f".. _cite-{slug}:", "", work, "=" * len(work), ""])
    lines.append(f"**{author}** — *{work}*")
    if pub_line:
        lines.append(f"   {pub_line}")
    if note:
        lines.extend(["", f"   {note}"])
    lines.extend(["", ".. citation-formats::", "", ".. backlinks::", ""])
    return "\n".join(lines)


def _sync_apparatus_pages(
    root: Path,
    ed_dir: Path,
    book_docsrc: Path,
    *,
    write: bool,
) -> list[str]:
    """Synchronize top-level JSON copies plus ``people/*.rst`` and ``bibliography/*.rst``."""
    changed: list[str] = []
    for fname in ("persons.json", "glossary.json", "citations.json"):
        src_j = ed_dir / fname
        dst_j = root / "resources" / fname
        if _copy_if_changed(src_j, dst_j, write=write):
            changed.append(f"resources/{fname}")

    persons_path = ed_dir / "persons.json"
    if persons_path.is_file():
        persons = json.loads(persons_path.read_text(encoding="utf-8"))
        people_dir = book_docsrc / "people"
        for key, item in persons.items():
            slug = re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")
            dst = people_dir / f"{slug}.rst"
            content = _render_person_rst(key, item)
            if _write_if_changed(dst, content, write=write):
                changed.append(f"people/{slug}.rst")

    cites_path = ed_dir / "citations.json"
    if cites_path.is_file():
        citations = json.loads(cites_path.read_text(encoding="utf-8"))
        bib_dir = root / "docsrc" / "bibliography"
        external_cites = "\n".join(
            p.read_text(encoding="utf-8", errors="ignore")
            for sub in ("sources", "concordance")
            for p in (root / "docsrc" / sub).glob("*.rst")
        )
        for key, item in citations.items():
            slug = re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")
            if f".. _cite-{slug}:" in external_cites:
                continue
            dst = bib_dir / f"{slug}.rst"
            if dst.is_file():
                continue
            content = _render_citation_rst(key, item)
            if _write_if_changed(dst, content, write=write):
                changed.append(f"bibliography/{slug}.rst")
    return changed


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Assemble ``docsrc/grundlagen/`` deterministically from ``resources/grundlagen/``."""
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root
        else Path(__file__).resolve().parents[3]
    )
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / EDITION_SLUG

    audit = audit_edition_structure(ed_dir)
    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    smap_units: dict[str, Any] = smap.get("units") or {}
    containers: list[dict[str, Any]] = smap.get("collections") or []

    diffs: list[str] = []

    # 1. Build all declarative .. collection:: containers (Book Root + Chapters I-VII)
    coll_results = sync_collection_containers(book_docsrc, containers, write=write)
    for cr in coll_results:
        if cr.get("changed"):
            diffs.append(str(cr.get("path") or "index.rst"))

    # 1b. Sync top-level registry JSON copies + people/*.rst & bibliography/*.rst
    diffs.extend(_sync_apparatus_pages(root, ed_dir, book_docsrc, write=write))

    # 2. Build Book Root & Chapter summaries + 1899 German title page
    diffs.extend(_render_title_de(folios_dir, book_docsrc, write=write))
    sum_dir = ed_dir / "summaries"
    for cname, sfile, tracks_str, f_list in [
        (
            "",
            "book_root.rst",
            "English: index | German (1899): title-de | Townsend (1902): townsend | Summary: summary",
            "0005, 0007",
        ),
        *[
            (
                f"chapter_0{i}",
                f"chapter_0{i}.rst",
                "English: index | German (1899): de | Townsend (1902): townsend | Summary: summary",
                "",
            )
            for i in range(1, 8)
        ],
    ]:
        src_s = sum_dir / sfile
        if not src_s.is_file():
            continue
        _, sbody = _split_source_meta_and_body(src_s.read_text(encoding="utf-8"))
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
        if _write_if_changed(dst_s, rendered_s, write=write):
            diffs.append(dst_s.relative_to(book_docsrc).as_posix())

    # 3. Partition full diplomatic 1899 German folios across all 42 units
    folios_by_unit = _partition_folios_by_unit(folios_dir, smap_folios)

    en_dir = ed_dir / "en"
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
        title_de = str(umeta.get("title_de") or umeta.get("title_en") or unit_path)
        unit_figures: list[dict[str, Any]] = list(umeta.get("figures") or [])

        changed_files: list[str] = []

        # Sync calibrated 1899 SVGs directly into unit_dir
        for fg in unit_figures:
            svg_name = str(fg.get("svg") or "")
            if svg_name and _copy_if_changed(folios_dir / svg_name, unit_dir / svg_name, write=write):
                svg_copied += 1
                changed_files.append(svg_name)

        card_img = (
            str(unit_figures[0]["svg"])
            if unit_figures and unit_figures[0].get("svg")
            else ""
        )

        has_townsend = (tw_dir / slug_fn).is_file()
        is_contents = unit_path == "contents"
        if has_townsend:
            tracks_val = (
                "English: index | German (1899): de | Townsend (1902): townsend "
                "| Summary: summary | Notes: notes"
            )
            toctree_entries = ["de", "townsend", "summary", "notes"]
        else:
            tracks_val = "English: index | German (1899): de | Summary: summary | Notes: notes"
            toctree_entries = ["de", "summary", "notes"]

        # Track 1: Primary English (GEOMETOR Semantic Translation) -> index.rst
        en_src = en_dir / slug_fn
        if en_src.is_file():
            en_meta, en_body = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            excerpt = (
                en_meta.get("excerpt")
                or f"{umeta.get('title_en', unit_path)} in David Hilbert's 1899 Foundations of Geometry."
            )
            fm = [
                ":layout: book",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if en_meta.get("subtitle"):
                fm.append(f":subtitle: {en_meta['subtitle']}")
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
            toc_block = (
                "\n\n.. toctree::\n   :hidden:\n\n"
                + "\n".join(f"   {t}" for t in toctree_entries)
                + "\n"
            )
            rendered_en = "\n".join(fm) + "\n\n" + en_body.strip() + toc_block
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=write):
                changed_files.append("index.rst")

        # Track 2: 1899 German Original compiled straight from folios/<NNNN>.rst -> de.rst
        u_recs = folios_by_unit.get(unit_path) or []
        if u_recs:
            head_de, sub_de = _split_section_title(title_de)
            raw_de = assemble_unit_folios(
                u_recs,
                edition_slug="",
                heading=head_de,
                subtitle=sub_de,
                canonical_id=canon_id,
                order=int(order_val),
                track_type="de",
                rst_class="german-source",
                skip_leading_headings=True,
                strip_superseded_pngs=True,
                emit_inline_folios=False,
            )
            _, de_body = _split_source_meta_and_body(raw_de)
            de_body = _inject_de_anchors(unit_path, de_body)
            fm_de = [
                ":layout: book",
                ":type: de",
                ":language: de",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if sub_de:
                fm_de.append(f":subtitle: {sub_de}")
            if is_contents:
                fm_de.append(":historical_toc: true")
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

        # Track 5: Notes + deterministic GitHub provenance table -> notes.rst
        not_src = notes_dir / slug_fn
        if not_src.is_file():
            _, not_body = _split_source_meta_and_body(not_src.read_text(encoding="utf-8"))
        else:
            not_title = f"{umeta.get('title_en', unit_path)} — Notes"
            not_body = f"{not_title}\n{'=' * len(not_title)}"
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

        for cf in changed_files:
            diffs.append(f"{unit_path}/{cf}")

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
        "diffs": [] if write else diffs,
    }
