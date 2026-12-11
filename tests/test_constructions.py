"""Unit tests for exact symbolic geometric constructions and Studio script compilation."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import sympy as sp

from geometor.hilbert.constructions import (
    build_desargues_affine,
    build_parallel_without_compass,
    build_pascal_affine,
    build_perpendicular_without_compass,
    verify_non_desarguesian_ellipse,
)


def test_pascal_affine_exact_parallelism() -> None:
    res = build_pascal_affine()
    assert res["spread"] == 0
    assert {"O", "A", "B", "C", "A1", "B1", "C1"}.issubset(res["points"])

    res2 = build_pascal_affine(
        a=sp.Rational(2, 3),
        b=sp.Rational(5, 4),
        c=sp.Rational(7, 2),
        a1_t=sp.Rational(5, 3),
        slope=sp.Rational(2, 5),
    )
    assert res2["spread"] == 0


def test_desargues_affine_exact_parallelism() -> None:
    res = build_desargues_affine(scale=sp.Rational(5, 3))
    assert res["spread"] == 0
    assert {"O", "A", "B", "C", "A1", "B1", "C1"}.issubset(res["points"])


def test_non_desarguesian_ellipse_refraction_counterexample() -> None:
    res = verify_non_desarguesian_ellipse()
    assert res.f_x_sq > res.max_tangent_bound_sq
    assert res.y_axis_x_intercept == sp.Rational(-1, 6)
    assert res.x_intercepts_differ is True
    assert res.diag_x_intercept != res.y_axis_x_intercept


def test_theorem_40_straightedge_and_segment_transporter() -> None:
    p2 = build_parallel_without_compass()
    assert {"A", "B", "P", "C", "Q"}.issubset(p2["points"])

    p5 = build_perpendicular_without_compass()
    assert p5["spread"] == 1
    assert {"A", "B", "C", "D", "E", "F", "H"}.issubset(p5["points"])


def test_studio_script_storyboard_compiles() -> None:
    scr_path = (
        Path(__file__).resolve().parents[1]
        / "videos"
        / "grundlagen"
        / "theorem_33_non_desarguesian"
        / "script.scr"
    )
    assert scr_path.is_file()

    studio_py = Path("/home/phi/.local/share/uv/tools/photon-platform-studio/bin/python3")
    if studio_py.is_file():
        probe = (
            "import json; from pathlib import Path; "
            "from photon_platform.studio.script_compiler import compile_scr_text; "
            f"p = Path({str(scr_path)!r}); "
            "out = {v: compile_scr_text(p.read_text(), p.parent, variant=v) for v in ('16x9', '9x16')}; "
            "print(json.dumps({k: [(len(s.get('subslides', [])), "
            "any(sub.get('is_punchline') for sub in s.get('subslides', [])), "
            "all(Path(sub['svg_path']).is_file() for sub in s.get('subslides', []) if sub.get('svg_path'))) "
            "for s in v] for k, v in out.items()}))"
        )
        res = subprocess.run([str(studio_py), "-c", probe], capture_output=True, text=True, check=True)
        parsed = json.loads(res.stdout)
        for variant in ("16x9", "9x16"):
            assert len(parsed[variant]) == 4
            assert sum(item[0] for item in parsed[variant]) == 16
            assert any(item[1] for item in parsed[variant])
            assert all(item[2] for item in parsed[variant])
    else:
        assert "=== introduction ===" in scr_path.read_text(encoding="utf-8")
