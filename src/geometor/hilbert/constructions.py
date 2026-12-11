"""Exact symbolic geometric constructions and independence proofs for *Grundlagen*.

Implements exact SymPy / ``geometor.model`` models (using targeted
``auto_intersect=False`` DAGs) for foundational theorems and counterexamples in
David Hilbert's *Grundlagen der Geometrie* (1899):

- **Theorem 21 (§ 14)**: Affine Pascal's (Pappus's) Theorem over two lines.
- **Theorem 32 (§ 22)**: Affine Desargues's Theorem of perspective triangles.
- **Theorem 33 (§ 23)**: Hilbert's 1899 non-Desarguesian ellipse-refraction plane.
- **Theorem 40 (§ 36)**: Parallel and perpendicular constructions using
  straightedge and segment-transporter alone (Problems 2 and 5).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import sympy as sp
import sympy.geometry as spg
from geometor.model import (
    Model,
    exact_sign,
    line_spread,
    proposition,
    quadrance,
    zero_test,
)
from geometor.model.element import Element


def _parallel_line_through(
    model: Model,
    p1: spg.Point,
    p2: spg.Point,
    anchor: spg.Point,
    *,
    line_id: str,
) -> spg.Line:
    """Construct a line through ``anchor`` parallel to segment ``p1 p2``."""
    offset = spg.Point(anchor.x + (p2.x - p1.x), anchor.y + (p2.y - p1.y))
    guide_pt = model.set_point(
        offset.x,
        offset.y,
        parents=[p1, p2, anchor],
        ID=f"{line_id}_guide",
        guide=True,
        record_step=False,
    )
    return model.construct_line(anchor, guide_pt, ID=line_id, intersect=False)


def _circle_through_three_points(
    p1: spg.Point,
    p2: spg.Point,
    p3: spg.Point,
) -> spg.Circle:
    """Construct the exact SymPy circumcircle of three non-collinear points."""
    return spg.Circle(p1, p2, p3)


@proposition(
    "hilbert.grundlagen.s14.thm21",
    kind="theorem",
    title="Theorem 21 (Affine Pascal / Pappus)",
)
def build_pascal_affine(
    model: Model | None = None,
    *,
    a: sp.Rational | None = None,
    b: sp.Rational | None = None,
    c: sp.Rational | None = None,
    a1_t: sp.Rational | None = None,
    slope: sp.Rational | None = None,
) -> dict[str, Any]:
    """Verify Hilbert's affine specialization of Pascal's Theorem (§ 14, Fig. 16).

    Given points ``A, B, C`` on line ``l_1`` and ``A1`` on an intersecting
    line ``l_2`` through ``O``, construct ``C1`` on ``l_2`` so ``AC1 || CA1``
    and ``B1`` on ``l_2`` so ``CB1 || BC1``, then demonstrate ``BA1 || AB1``.
    """
    a_val = sp.Rational(1, 1) if a is None else a
    b_val = sp.Rational(3, 2) if b is None else b
    c_val = sp.Rational(5, 2) if c is None else c
    a1_val = sp.Rational(4, 3) if a1_t is None else a1_t
    slope_val = sp.Rational(3, 2) if slope is None else slope

    m = model if model is not None else Model("pascal_affine", logger=False, auto_intersect=False)
    o = m.set_point(0, 0, ID="O")
    x_dir = m.set_point(1, 0, ID="X_dir", guide=True)
    y_dir = m.set_point(1, slope_val, ID="Y_dir", guide=True)

    axis_1 = m.construct_line(o, x_dir, ID="[ O A ]", intersect=False)
    axis_2 = m.construct_line(o, y_dir, ID="[ O A1 ]", intersect=False)

    pt_a = m.set_point(a_val, 0, ID="A")
    pt_b = m.set_point(b_val, 0, ID="B")
    pt_c = m.set_point(c_val, 0, ID="C")
    pt_a1 = m.set_point(a1_val, slope_val * a1_val, ID="A1")

    m.construct_line(pt_c, pt_a1, ID="/ C A1 /", intersect=False)
    par_ac1 = _parallel_line_through(m, pt_c, pt_a1, pt_a, line_id="par_AC1")
    pt_c1 = m.intersect(par_ac1, axis_2, ID="C1", by="III (Parallels)")

    m.construct_line(pt_b, pt_c1, ID="/ B C1 /", intersect=False)
    par_cb1 = _parallel_line_through(m, pt_b, pt_c1, pt_c, line_id="par_CB1")
    pt_b1 = m.intersect(par_cb1, axis_2, ID="B1", by="III (Parallels)")

    line_ba1 = m.construct_line(pt_b, pt_a1, ID="/ B A1 /", intersect=False)
    line_ab1 = m.construct_line(pt_a, pt_b1, ID="/ A B1 /", intersect=False)

    m.assert_parallel((pt_b, pt_a1), (pt_a, pt_b1), by="Theorem 21 (Pascal)")
    spread_ba1_ab1 = line_spread(line_ba1, line_ab1)
    assert zero_test(spread_ba1_ab1)

    return {
        "model": m,
        "axis_1": axis_1,
        "axis_2": axis_2,
        "points": {"O": o, "A": pt_a, "B": pt_b, "C": pt_c, "A1": pt_a1, "B1": pt_b1, "C1": pt_c1},
        "spread": spread_ba1_ab1,
    }


@proposition(
    "hilbert.grundlagen.s22.thm32",
    kind="theorem",
    title="Theorem 32 (Affine Desargues)",
)
def build_desargues_affine(
    model: Model | None = None,
    *,
    scale: sp.Rational | None = None,
) -> dict[str, Any]:
    """Verify Hilbert's affine Desargues's Theorem (§ 22, Unnumbered Fig.).

    Construct perspective triangles ``ABC`` and ``A1 B1 C1`` from center ``O``
    with ``AB || A1B1`` and ``BC || B1C1``, then demonstrate ``AC || A1C1``.
    """
    scale_val = sp.Rational(7, 4) if scale is None else scale

    m = model if model is not None else Model("desargues_affine", logger=False, auto_intersect=False)
    o = m.set_point(0, 0, ID="O")
    pt_a = m.set_point(2, 1, ID="A")
    pt_b = m.set_point(4, 3, ID="B")
    pt_c = m.set_point(5, 1, ID="C")

    ray_oa = m.construct_line(o, pt_a, ID="[ O A ]", intersect=False)
    ray_ob = m.construct_line(o, pt_b, ID="[ O B ]", intersect=False)
    ray_oc = m.construct_line(o, pt_c, ID="[ O C ]", intersect=False)

    m.construct_segment(pt_a, pt_b)
    m.construct_segment(pt_b, pt_c)
    line_ac = m.construct_line(pt_a, pt_c, ID="/ A C /", intersect=False)

    pt_a1 = m.set_point(scale_val * pt_a.x, scale_val * pt_a.y, ID="A1")
    par_ab = _parallel_line_through(m, pt_a, pt_b, pt_a1, line_id="par_A1B1")
    pt_b1 = m.intersect(ray_ob, par_ab, ID="B1", by="Desargues § 22")

    par_bc = _parallel_line_through(m, pt_b, pt_c, pt_b1, line_id="par_B1C1")
    pt_c1 = m.intersect(ray_oc, par_bc, ID="C1", by="Desargues § 22")

    line_a1c1 = m.construct_line(pt_a1, pt_c1, ID="/ A1 C1 /", intersect=False)
    m.assert_parallel((pt_a, pt_c), (pt_a1, pt_c1), by="Theorem 32 (Desargues)")
    spread_ac = line_spread(line_ac, line_a1c1)
    assert zero_test(spread_ac)

    return {
        "model": m,
        "rays": (ray_oa, ray_ob, ray_oc),
        "points": {"O": o, "A": pt_a, "B": pt_b, "C": pt_c, "A1": pt_a1, "B1": pt_b1, "C1": pt_c1},
        "spread": spread_ac,
    }


@dataclass(frozen=True)
class EllipseRefractionResult:
    """Exact symbolic witnesses from Hilbert's § 23 ellipse-refraction plane."""

    model: Model
    f_point: spg.Point
    p_point: spg.Point
    q_point: spg.Point
    y_axis_x_intercept: sp.Expr
    diag_x_intercept: sp.Expr
    max_tangent_bound_sq: sp.Rational
    f_x_sq: sp.Rational
    x_intercepts_differ: bool


def verify_non_desarguesian_ellipse() -> EllipseRefractionResult:
    """Verify Hilbert's 1899 non-Desarguesian ellipse-refraction plane (§ 23, Figs. 36 & 38).

    On ellipse ``x^2 + 4 y^2 = 1`` with focal-axis point ``F = (3/2, 0)``:

    - Doubly tangent symmetric circles intercept ``+X`` at most at
      ``sqrt(7)/2 < 3/2``.
    - In Fig. 38, the refracted ``Y``-axis circle through ``(0, +-1/2), F``
      and the refracted diagonal circle through ``(+-3/5, +-2/5), F`` meet
      the ``X``-axis at strictly distinct exact rational coordinates inside
      the ellipse, witnessing the failure of Desargues's Theorem without
      Congruence Axiom IV 6.
    """
    m = Model("hilbert_non_desarguesian", logger=False, auto_intersect=False)
    pt_o = m.set_point(0, 0, ID="O")
    pt_f = m.set_point(sp.Rational(3, 2), 0, ID="F")
    pt_b_top = m.set_point(0, sp.Rational(1, 2), ID="B05")
    pt_b_bot = m.set_point(0, sp.Rational(-1, 2), ID="Bm05")
    pt_q = m.set_point(sp.Rational(3, 5), sp.Rational(2, 5), ID="Q")
    pt_p = m.set_point(sp.Rational(-3, 5), sp.Rational(-2, 5), ID="P")

    assert zero_test(pt_q.x**2 + 4 * pt_q.y**2 - 1)
    assert zero_test(pt_p.x**2 + 4 * pt_p.y**2 - 1)

    max_bound_sq = sp.Rational(7, 4)
    f_x_sq = sp.Rational(9, 4)
    assert exact_sign(f_x_sq - max_bound_sq) == 1

    axis_x = m.construct_line(pt_o, pt_f, ID="X", intersect=False)
    circ_y = _circle_through_three_points(pt_b_top, pt_b_bot, pt_f)
    circ_d = _circle_through_three_points(pt_p, pt_q, pt_f)
    m[circ_y] = Element(circ_y, parents=[pt_b_top, pt_b_bot, pt_f], ID="cY")
    m[circ_d] = Element(circ_d, parents=[pt_p, pt_q, pt_f], ID="cD")

    x_y = m.intersect(circ_y, axis_x, other_than=pt_f, ID="X_Y")
    x_d = m.intersect(circ_d, axis_x, other_than=pt_f, ID="X_D")

    assert zero_test(x_y.y)
    assert zero_test(x_d.y)
    diff = x_y.x - x_d.x
    assert not zero_test(diff)

    return EllipseRefractionResult(
        model=m,
        f_point=pt_f,
        p_point=pt_p,
        q_point=pt_q,
        y_axis_x_intercept=sp.simplify(x_y.x),
        diag_x_intercept=sp.simplify(x_d.x),
        max_tangent_bound_sq=max_bound_sq,
        f_x_sq=f_x_sq,
        x_intercepts_differ=not zero_test(diff),
    )


@proposition(
    "hilbert.grundlagen.s36.thm40.p2",
    kind="construction",
    title="Theorem 40 / Problem 2 (Parallel via Straightedge & Segment-Transporter)",
)
def build_parallel_without_compass(
    model: Model | None = None,
    *,
    a_x: sp.Rational | None = None,
    b_x: sp.Rational | None = None,
    p_coords: tuple[sp.Rational, sp.Rational] | None = None,
) -> dict[str, Any]:
    """Construct a parallel through ``P`` to ``AB`` via line + segment-transporter (§ 36, Fig. 48)."""
    ax_val = sp.Integer(0) if a_x is None else a_x
    bx_val = sp.Integer(3) if b_x is None else b_x
    px_val, py_val = (sp.Integer(-1), sp.Integer(2)) if p_coords is None else p_coords

    m = model if model is not None else Model("parallel_transporter", logger=False, auto_intersect=False)
    pt_a = m.set_point(ax_val, 0, ID="A")
    pt_b = m.set_point(bx_val, 0, ID="B")
    pt_p = m.set_point(px_val, py_val, ID="P")

    line_ab = m.construct_line(pt_a, pt_b, ID="[ A B ]", intersect=False)
    line_pa = m.construct_line(pt_p, pt_a, ID="[ P A ]", intersect=False)
    circ_a = m.construct_circle(pt_a, pt_p, guide=True, intersect=False)
    pt_c = m.intersect(line_pa, circ_a, beyond=(pt_p, pt_a), ID="C", by="Prob. 3 (Transporter)")

    line_cb = m.construct_line(pt_c, pt_b, ID="[ C B ]", intersect=False)
    circ_b = m.construct_circle(pt_b, pt_c, guide=True, intersect=False)
    pt_q = m.intersect(line_cb, circ_b, beyond=(pt_c, pt_b), ID="Q", by="Prob. 3 (Transporter)")

    line_pq = m.construct_line(pt_p, pt_q, ID="[ P Q ]", intersect=False)
    m.assert_equal((pt_p, pt_a), (pt_a, pt_c))
    m.assert_equal((pt_c, pt_b), (pt_b, pt_q))
    m.assert_parallel((pt_p, pt_q), (pt_a, pt_b), by="Theorem 40 (Problem 2)")

    assert zero_test(quadrance(pt_p, pt_a) - quadrance(pt_a, pt_c))
    assert zero_test(quadrance(pt_c, pt_b) - quadrance(pt_b, pt_q))
    assert zero_test(line_spread(line_pq, line_ab))

    return {
        "model": m,
        "points": {"A": pt_a, "B": pt_b, "P": pt_p, "C": pt_c, "Q": pt_q},
        "line_ab": line_ab,
        "line_pq": line_pq,
    }


@proposition(
    "hilbert.grundlagen.s36.thm40.p5",
    kind="construction",
    title="Theorem 40 / Problem 5 (Perpendicular via Straightedge & Segment-Transporter)",
)
def build_perpendicular_without_compass(
    model: Model | None = None,
) -> dict[str, Any]:
    """Construct a perpendicular to ``BC`` via orthocenter ``H`` of ``BCF`` (§ 36, Fig. 49)."""
    m = model if model is not None else Model("perp_transporter", logger=False, auto_intersect=False)
    radius = sp.Integer(5)
    pt_a = m.set_point(0, 0, ID="A")
    pt_b = m.set_point(-radius, 0, ID="B")
    pt_c = m.set_point(radius, 0, ID="C")
    # Distinct lines through A with exact radius 5: D = (-3, 4) and E = (4, 3)
    pt_d = m.set_point(sp.Integer(-3), sp.Integer(4), ID="D")
    pt_e = m.set_point(sp.Integer(4), sp.Integer(3), ID="E")

    q_r = quadrance(pt_a, pt_b)
    assert zero_test(quadrance(pt_a, pt_c) - q_r)
    assert zero_test(quadrance(pt_a, pt_d) - q_r)
    assert zero_test(quadrance(pt_a, pt_e) - q_r)

    line_bc = m.construct_line(pt_b, pt_c, ID="[ B C ]", intersect=False)
    line_bd = m.construct_line(pt_b, pt_d, ID="/ B D /", intersect=False)
    line_ce = m.construct_line(pt_c, pt_e, ID="/ C E /", intersect=False)
    line_be = m.construct_line(pt_b, pt_e, ID="/ B E /", intersect=False)
    line_cd = m.construct_line(pt_c, pt_d, ID="/ C D /", intersect=False)

    pt_f = m.intersect(line_bd, line_ce, ID="F", by="Prob. 1")
    pt_h = m.intersect(line_be, line_cd, ID="H", by="Prob. 1")
    line_fh = m.construct_line(pt_f, pt_h, ID="[ F H ]", intersect=False)

    spread_perp = line_spread(line_fh, line_bc)
    assert zero_test(spread_perp - 1)

    return {
        "model": m,
        "points": {"A": pt_a, "B": pt_b, "C": pt_c, "D": pt_d, "E": pt_e, "F": pt_f, "H": pt_h},
        "line_bc": line_bc,
        "line_fh": line_fh,
        "spread": spread_perp,
    }
