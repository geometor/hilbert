"""Comprehensive test suite for `geometor-hilbert` Book Codex, parsers, 1899 figures, and apparatus."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.hilbert import (
    __version__,
    apparatus_slug,
    load_apparatus,
    verify_sources_manifest,
)
from geometor.hilbert.chapters_meta import SECTIONS_META, UNITS

REPO_ROOT = Path(__file__).resolve().parents[1]
DOCSRC = REPO_ROOT / "docsrc"
GRUNDLAGEN_DIR = DOCSRC / "grundlagen"
FOLIOS_DIR = REPO_ROOT / "resources" / "grundlagen" / "folios"


def test_package_version() -> None:
    """Package exposes a semantic version string."""
    assert __version__ == "0.2.2"


def test_sources_manifest_sha256_integrity() -> None:
    """Both verbatim primary witnesses match SHA-256 digests and byte lengths."""
    results = verify_sources_manifest(REPO_ROOT)
    assert len(results) == 2
    ids = {r["id"] for r in results}
    assert ids == {"townsend-1902-en", "teubner-1899-de"}
    assert all(r["verified"] is True for r in results)


def test_scholarly_apparatus_and_concordance_queries() -> None:
    """Concordance loader and cross-repository search helpers return accurate entries."""
    app = load_apparatus(REPO_ROOT)
    assert len(app.entries) == 13
    assert len(app.concordance_meta.get("edition_shifts", [])) == 5
    assert len(app.persons) >= 40
    assert len(app.glossary) >= 30
    assert len(app.citations) >= 30

    ch1 = app.by_chapter("chapter-1")
    assert len(ch1) == 6
    sec14 = app.by_section("14")
    assert len(sec14) == 1 and sec14[0].id == "sec-13-17-proportion"
    assert app.by_section("§ 14") == sec14

    assert any(e.id == "sec-06-07-congruence" for e in app.search_euclid("superposition"))
    assert any(e.id == "sec-06-07-congruence" for e in app.search_euclid("Post. 4"))
    assert any(e.id == "sec-03-04-order" for e in app.search_hoenen("Moore"))
    assert any(e.id == "sec-03-04-order" for e in app.search_hoenen("Hardy"))
    assert len(app.search_pappus()) >= 5
    assert any(e.id == "sec-13-17-proportion" for e in app.search_pappus("Hexagon"))


def test_codex_five_track_file_tree_and_book_layout() -> None:
    """All 42 Book Codex units, 8 collections, and 3-way apparatus pages declare `:layout: book`."""
    # Root 3-way apparatus directories
    for root_app in ("bibliography", "sources", "concordance"):
        assert (DOCSRC / root_app / "index.rst").is_file(), f"Missing docsrc/{root_app}/index.rst"

    apparatus_pages = [
        ("index.rst", ".. _grundlagen-index:"),
        ("title-de.rst", ".. _grundlagen-title-de:"),
        ("summary.rst", ""),
        ("concordance.rst", ".. _concordance:"),
        ("people/index.rst", ".. _persons:"),
        ("glossary.rst", ".. _glossary:"),
    ]
    for fname, anchor in apparatus_pages:
        fpath = GRUNDLAGEN_DIR / fname
        assert fpath.is_file(), f"Missing apparatus page: {fpath}"
        txt = fpath.read_text(encoding="utf-8")
        assert txt.startswith(":layout: book\n"), f"{fname} missing :layout: book header"
        if anchor:
            assert anchor in txt, f"{fname} missing anchor {anchor}"

    assert len(UNITS) == 9

    # Standalone 5-track units: introduction and conclusion
    for standalone in ("introduction", "conclusion"):
        for track in ("index", "de", "townsend", "summary", "notes"):
            tpath = GRUNDLAGEN_DIR / standalone / f"{track}.rst"
            assert tpath.is_file(), f"Missing track file: {tpath}"
            txt = tpath.read_text(encoding="utf-8")
            assert txt.startswith(":layout: book\n"), f"{tpath.name} missing :layout: book"

    # Authentic 1899 printed Inhalt unit (4 tracks)
    for track in ("index", "de", "summary", "notes"):
        tpath = GRUNDLAGEN_DIR / "contents" / f"{track}.rst"
        assert tpath.is_file(), f"Missing 1899 contents track file: {tpath}"
        txt = tpath.read_text(encoding="utf-8")
        assert txt.startswith(":layout: book\n"), f"{tpath.name} missing :layout: book"

    # 7 Chapter Containers with declarative .. collection::
    for ch_idx in range(1, 8):
        cpath = GRUNDLAGEN_DIR / f"chapter_{ch_idx:02d}" / "index.rst"
        assert cpath.is_file(), f"Missing chapter container: {cpath}"
        txt = cpath.read_text(encoding="utf-8")
        assert txt.startswith(":layout: book\n"), f"{cpath.name} missing :layout: book"
        assert ".. collection::" in txt
        assert f".. _grundlagen-chapter-{ch_idx}:" in txt
        assert f".. _grundlagen-chapter-{ch_idx}-en:" in txt

    # 39 Atomic Sections across 5 tracks
    sec_to_ch = {
        s: ch_idx
        for ch_idx, secs in [
            (1, range(1, 9)),
            (2, range(9, 13)),
            (3, range(13, 18)),
            (4, range(18, 22)),
            (5, range(22, 31)),
            (6, range(31, 36)),
            (7, range(36, 40)),
        ]
        for s in secs
    }
    assert len(sec_to_ch) == 39
    for s_num, ch_idx in sec_to_ch.items():
        sec_dir = GRUNDLAGEN_DIR / f"chapter_{ch_idx:02d}" / f"sec_{s_num:02d}"
        assert sec_dir.is_dir(), f"Missing section dir: {sec_dir}"
        for track in ("index", "de", "townsend", "summary", "notes"):
            tpath = sec_dir / f"{track}.rst"
            assert tpath.is_file(), f"Missing section track file: {tpath}"
            txt = tpath.read_text(encoding="utf-8")
            assert txt.startswith(":layout: book\n"), f"{tpath.name} missing :layout: book"
            assert ":tracks:" in txt
            assert f":canonical_id: § {s_num}" in txt
        assert f".. _grundlagen-en-s{s_num}:" in (sec_dir / "index.rst").read_text(encoding="utf-8")
        assert f".. _grundlagen-de-s{s_num}:" in (sec_dir / "de.rst").read_text(encoding="utf-8")


def test_all_sections_and_44_theorems_present_in_both_languages() -> None:
    """EN and DE tracks contain all 41 section anchors (0..40) and Theorems 1..44; Townsend carries Preface & Appendix."""
    assert len(SECTIONS_META) == 41
    en_files = (
        [GRUNDLAGEN_DIR / "introduction" / "index.rst"]
        + sorted(GRUNDLAGEN_DIR.glob("chapter_*/sec_*/index.rst"))
        + [GRUNDLAGEN_DIR / "conclusion" / "index.rst"]
    )
    de_files = (
        [GRUNDLAGEN_DIR / "introduction" / "de.rst"]
        + sorted(GRUNDLAGEN_DIR.glob("chapter_*/sec_*/de.rst"))
        + [GRUNDLAGEN_DIR / "conclusion" / "de.rst"]
    )
    tw_files = (
        [GRUNDLAGEN_DIR / "introduction" / "townsend.rst"]
        + sorted(GRUNDLAGEN_DIR.glob("chapter_*/sec_*/townsend.rst"))
        + [GRUNDLAGEN_DIR / "conclusion" / "townsend.rst"]
    )
    en_blob = "\n".join(p.read_text(encoding="utf-8") for p in en_files)
    de_blob = "\n".join(p.read_text(encoding="utf-8") for p in de_files)
    tw_blob = "\n".join(p.read_text(encoding="utf-8") for p in tw_files)

    en_secs = {int(m) for m in re.findall(r"\.\. _grundlagen-en-s(\d+):", en_blob)}
    de_secs = {int(m) for m in re.findall(r"\.\. _grundlagen-de-s(\d+):", de_blob)}
    assert en_secs == set(range(41))
    assert de_secs == set(range(41))

    en_thms = {int(m) for m in re.findall(r"\.\. _grundlagen-en-thm-(\d+):", en_blob)}
    de_thms = {int(m) for m in re.findall(r"\.\. _grundlagen-de-thm-(\d+):", de_blob)}
    assert en_thms == set(range(1, 45))
    assert de_thms == set(range(1, 45))

    assert ".. _grundlagen-en-preface:" in tw_blob
    assert ".. _grundlagen-en-appendix:" in tw_blob


def test_calibrated_1899_svg_figures_and_picture_directives() -> None:
    """All 52 original 1899 SVGs are valid `.euclid-graphic` diagrams referenced across EN, DE, and Townsend."""
    expected_svgs = {p.name for p in FOLIOS_DIR.glob("[0-9][0-9][0-9][0-9].g*.svg")}
    assert len(expected_svgs) == 52

    assembled_svgs = sorted(GRUNDLAGEN_DIR.rglob("[0-9][0-9][0-9][0-9].g*.svg"))
    assert {p.name for p in assembled_svgs} == expected_svgs

    for svg_path in assembled_svgs:
        raw = svg_path.read_text(encoding="utf-8")
        assert "<script" not in raw.lower(), f"{svg_path.name} contains inline <script>"
        root = ET.fromstring(raw)
        assert "euclid-graphic" in root.attrib.get("class", ""), (
            f"{svg_path.name} missing euclid-graphic class"
        )

    for track_glob in ("index.rst", "de.rst", "townsend.rst"):
        track_files = sorted(GRUNDLAGEN_DIR.glob(f"chapter_*/sec_*/{track_glob}"))
        blob = "\n".join(p.read_text(encoding="utf-8") for p in track_files)
        referenced = set(re.findall(r"\.\. picture:: ([0-9]{4}\.g\d+\.svg)", blob))
        assert referenced == expected_svgs, (
            f"Track {track_glob} missing SVGs: {sorted(expected_svgs - referenced)}"
        )


def _check_balanced_braces(expr: str) -> bool:
    """Return True iff curly braces `{...}` are balanced in a TeX math expression."""
    depth = 0
    i = 0
    while i < len(expr):
        if expr[i] == "\\" and i + 1 < len(expr):
            i += 2
            continue
        if expr[i] == "{":
            depth += 1
        elif expr[i] == "}":
            depth -= 1
            if depth < 0:
                return False
        i += 1
    return depth == 0


def test_no_residual_latex_or_embedded_python_and_valid_rst_math() -> None:
    """Codex RST files use valid Sphinx `:math:` / `.. math::`, zero raw `$`, and zero residual TeX."""
    forbidden_latex = re.compile(
        r"\\(?:begin\{(?:itemize|center|tabular|flushright|scshape|small)\}|"
        r"emph\{|textit\{|textbf\{|scshape\b|pageref\{|footnote\{|rfa\{|S\b|[!,])"
    )
    inline_math_re = re.compile(r":math:`([^`]+)`")
    inline_geom_re = re.compile(r":g:`([^`]+)`")
    display_math_re = re.compile(
        r"(?m)^([ \t]*)\.\. math::\s*\n\n((?:\1[ \t]+[^\n]*\n|\n)+)"
    )

    inline_count = 0
    geom_count = 0
    display_count = 0

    for rst_path in sorted(GRUNDLAGEN_DIR.rglob("*.rst")):
        txt = rst_path.read_text(encoding="utf-8")
        assert "@@" not in txt, f"Unresolved placeholder in {rst_path}"
        assert ".. code-block:: python" not in txt, f"Embedded python block in {rst_path}"
        assert ".. literalinclude::" not in txt, f"Embedded literalinclude in {rst_path}"
        assert "$" not in txt, f"Raw dollar math delimiter found in {rst_path}"

        for m in display_math_re.finditer(txt):
            body = m.group(2).strip()
            assert body, f"Empty .. math:: block in {rst_path}"
            assert _check_balanced_braces(body), (
                f"Unbalanced braces in .. math:: in {rst_path}: {body[:80]!r}"
            )
            display_count += 1

        no_disp = display_math_re.sub("DISPLAYMATH\n", txt)
        for lineno, line in enumerate(no_disp.splitlines(), 1):
            for im in inline_math_re.finditer(line):
                expr = im.group(1)
                assert expr.strip(), f"Empty :math: role at {rst_path.name}:{lineno}"
                assert _check_balanced_braces(expr), (
                    f"Unbalanced braces in :math: at {rst_path.name}:{lineno}: {expr!r}"
                )
                inline_count += 1

            for gm in inline_geom_re.finditer(line):
                assert gm.group(1).strip(), f"Empty :g: role at {rst_path.name}:{lineno}"
                geom_count += 1

            prose_only = inline_math_re.sub("INLINEMATH", line)
            match = forbidden_latex.search(prose_only)
            assert match is None, (
                f"Residual LaTeX {match.group(0)!r} in {rst_path.name}:{lineno}"
            )

    assert inline_count + geom_count >= 5000, (
        f"Expected >= 5000 :math:/:g: roles, found {inline_count} + {geom_count}"
    )
    assert display_count >= 350, f"Expected >= 350 .. math:: blocks, found {display_count}"


def _extract_role_target(body: str) -> str:
    m = re.search(r"<([^>]+)>\s*$", body.strip())
    return m.group(1).strip() if m else body.strip()


def test_all_scholarly_roles_resolve_to_json_and_rst_anchors() -> None:
    """Every `:person:`, `:term:`, and `:cite:` role resolves to registry keys and RST anchors."""
    app = load_apparatus(REPO_ROOT)
    cite_rst = "\n".join(
        p.read_text(encoding="utf-8")
        for folder in ("bibliography", "sources", "concordance")
        for p in sorted((DOCSRC / folder).glob("*.rst"))
    )
    per_rst = "\n".join(p.read_text(encoding="utf-8") for p in sorted((GRUNDLAGEN_DIR / "people").glob("*.rst")))
    glo_rst = (GRUNDLAGEN_DIR / "glossary.rst").read_text(encoding="utf-8")

    role_re = re.compile(r":(person|term|cite):`([^`]+)`")
    count = 0
    for rst_path in sorted(DOCSRC.rglob("*.rst")):
        if "modules/api" in str(rst_path):
            continue
        txt = rst_path.read_text(encoding="utf-8")
        for role_name, raw_body in role_re.findall(txt):
            target = _extract_role_target(raw_body)
            if not target:
                continue
            count += 1
            slug = apparatus_slug(target)
            if role_name == "person":
                assert target in app.persons, f"Missing person {target!r} in {rst_path.name}"
                assert f".. _person-{slug}:" in per_rst
            elif role_name == "term":
                assert target in app.glossary, f"Missing term {target!r} in {rst_path.name}"
                assert f".. _term-{slug}:" in glo_rst
            elif role_name == "cite":
                assert target in app.citations, f"Missing citation {target!r} in {rst_path.name}"
                assert f".. _cite-{slug}:" in cite_rst

    assert count >= 100
