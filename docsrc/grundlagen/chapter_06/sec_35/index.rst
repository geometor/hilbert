:layout: book
:canonical_id: § 35
:breadcrumb_title: § 35
:order: 35
:folios: 0082, 0083
:page: 76–77
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Demonstrates that every planar incidence theorem valid under Axioms I 1–2 and II–V reduces via coordinates over the algebraic domain Omega and the segment calculus to a combination of Desargues's and Pascal's theorems without invoking congruence.
:card_image: ../../chapter_03/sec_14/0037.g1.svg
:media_style: vector

.. _grundlagen-en-s35:

§ 35. Proof of Any Incidence Theorem by Means of Desargues's and Pascal's Theorems
==================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Every planar incidence theorem necessarily has the following form: one first selects a system of points and straight lines arbitrarily, or subject to the condition that united position is prescribed for certain of these points and straight lines; if one then constructs joining lines and points of intersection in the familiar manner, one arrives finally at a definite system of three straight lines of which the theorem asserts that they pass through one and the same point.

Suppose now that a planar geometry is given in which all of Axioms I 1–2, II–V are valid; by Chapter III, § 17 we can then, by means of a rectangular pair of axes, assign to every point a pair of numbers :math:`(x, y)` and to every straight line a ratio of three numbers :math:`(u : v : w)`. Here :math:`x, y, u, v, w` are in any case real numbers, of which :math:`u, v` do not both vanish, and the condition for united position of point and straight line,

.. math::

   ux + vy + w = 0,

signifies an equation in the ordinary sense. Conversely, whenever :math:`x, y, u, v, w` are numbers of the algebraic domain :math:`\Omega` constructed in § 9 and :math:`u, v` do not both vanish, we may certainly assume that the number pair :math:`(x, y)` and the number triple :math:`(u : v : w)` yield a point and a straight line respectively in the given geometry.

If we introduce the corresponding number pairs and number triples for all points and straight lines occurring in an arbitrary planar incidence theorem, then that incidence theorem asserts that a definite expression :math:`A(p_1, \dots, p_r)` with real coefficients, depending rationally upon certain parameters :math:`p_1, \dots, p_r`, always vanishes as soon as we substitute for those parameters any numbers whatsoever from the domain :math:`\Omega` considered in § 9. From this we conclude that the expression :math:`A(p_1, \dots, p_r)` must also vanish identically on the basis of the laws of calculation 7–12 in § 13.

Since :term:`Desargues's theorem <desarguesscher-satz>` holds in the given geometry by § 22, we can certainly also employ the :term:`segment calculus <streckenrechnung>` introduced in § 24, and owing to the validity of :term:`Pascal's theorem <pascalscher-satz>` the commutative law of multiplication also holds for this segment calculus, so that all the laws of calculation 7–12 in § 13 are valid in it.

By conceiving the axes of the previously used coordinate frame as chosen also for the axes of this new segment calculus, and the unit points :math:`E` and :math:`E'` as suitably fixed, we recognize the agreement of the new segment calculus with the earlier coordinate calculus.

In order to prove in the new segment calculus the identical vanishing of the expression :math:`A(p_1, \dots, p_r)`, the application of Desargues's and Pascal's theorems suffices; and thereby we recognize that every incidence theorem valid in the given geometry must always, by the construction of suitable auxiliary points and auxiliary straight lines, exhibit itself as a combination of Desargues's and Pascal's theorems. To prove the validity of the incidence theorem we therefore do *not* need to fall back upon the :term:`congruence theorems <congruenz>`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
