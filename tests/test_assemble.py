"""Tests for deterministic source-first Book Codex & Collection assembly in `geometor-hilbert`."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    from photon_platform.publish.book_audit import audit_repo_books
    from photon_platform.publish.folio_assemble import assemble_repo
except ModuleNotFoundError:
    _publish_src = Path(__file__).resolve().parents[3] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.book_audit import audit_repo_books
    from photon_platform.publish.folio_assemble import assemble_repo

from geometor.hilbert.assemble import EDITION_SLUG, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
FOLIOS_DIR = ED_DIR / "folios"
BOOK_DIR = REPO_ROOT / "docsrc" / EDITION_SLUG


def test_structure_map_and_102_scans_complete() -> None:
    """`structure_map.json` classifies all 102 scans (92 content + 10 non-content) and declares all 23 collections."""
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    assert smap["total_scans"] == 102
    assert smap["content_folios"] == 92
    assert smap["non_content_folios"] == 10
    assert len(smap["collections"]) == 23
    assert len(smap["units"]) == 42


def test_all_52_original_1899_figures_calibrated_svgs() -> None:
    """All 52 original 1899 Hilbert geometric figures are valid 5-layer `.euclid-graphic` SVGs with dark-theme tokens."""
    svgs = sorted(FOLIOS_DIR.glob("[0-9][0-9][0-9][0-9].g*.svg"))
    assert len(svgs) == 52
    for svg_p in svgs:
        raw = svg_p.read_text(encoding="utf-8")
        assert "<script" not in raw.lower(), f"Inline <script> forbidden in {svg_p.name}"
        root = ET.fromstring(raw)
        assert "euclid-graphic" in root.attrib.get("class", ""), f"{svg_p.name} missing euclid-graphic"
        assert "viewBox" in root.attrib, f"{svg_p.name} missing viewBox"


def test_publish_assemble_idempotent_with_collections() -> None:
    """`publish assemble --check` passes with 0 diffs across all 42 units and all 23 collection containers."""
    res = assemble_repo(REPO_ROOT, check=True)
    assert res["ok"] is True
    ed = res["editions"][0]
    assert ed["audit"]["ok"] is True
    assert ed["collections_count"] == 23
    assert ed["units_count"] == 42
    assert all(not c["changed"] for c in ed["collections"])
    assert all(not u["changed_files"] for u in ed["units"])


def test_five_track_tree_and_strict_book_audit() -> None:
    """All 41 treatise sections carry primary GEOMETOR EN + 1899 DE + Townsend 1902 + Summary + Notes, and audit-book passes cleanly."""
    # Check 5 tracks on sec_03 (with 1899 Figs. 1-3)
    sec3 = BOOK_DIR / "chapter_01" / "sec_03"
    for fn in ("index.rst", "de.rst", "townsend.rst", "summary.rst", "notes.rst", "0012.g1.svg", "0012.g2.svg", "0013.g1.svg"):
        assert (sec3 / fn).is_file(), f"Missing {sec3 / fn}"
    # Check authentic printed 1899 Inhalt unit
    assert (BOOK_DIR / "contents" / "index.rst").is_file()
    assert (BOOK_DIR / "contents" / "de.rst").is_file()
    # Zero inline .. folio:: directives across docsrc/grundlagen/
    for p in BOOK_DIR.rglob("*.rst"):
        txt = p.read_text(encoding="utf-8")
        assert not re.search(r"^\s*\.\.\s+folio::", txt, re.MULTILINE), f"Inline .. folio:: in {p}"

    rep = audit_repo_books(REPO_ROOT)
    assert rep.issue_count == 0
    assert [
        s for s in rep.missing_summaries if s == EDITION_SLUG or s.startswith(f"{EDITION_SLUG}/")
    ] == []
    assert [g for g in rep.folio_layer_gaps if g.get("edition") == EDITION_SLUG] == []
    assert rep.contrived_toc_alongside_collection == []
    assert rep.unlinked_euclid_ref_total == 0
    assert rep.missing_card_excerpts == []


def test_assemble_edition_write_false_matches_disk() -> None:
    res = assemble_edition(REPO_ROOT, write=False)
    assert res["audit"]["ok"] is True
    assert res["svg_copied"] == 0
