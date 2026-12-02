:layout: book
:canonical_id: § 22
:breadcrumb_title: § 22
:order: 22
:folios: 0055, 0056, 0057
:page: 49–51
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Formulates affine Desargues's theorem (Theorem 32) and proves that it is a necessary condition for embedding a plane in 3-space, holding automatically in any plane satisfying incidence, order, parallels, and congruence.
:card_image: 0056.g1.svg
:media_style: vector

.. _grundlagen-en-s22:

§ 22. Desargues's Theorem and Its Proof in the Plane Using the Congruence Axioms
================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Of the axioms laid down in Chapter I, those of Groups II–V are all partly linear and partly planar axioms; Axioms 3–7 of Group I are the only spatial axioms. In order to recognize clearly the significance of these spatial axioms, let us imagine some *planar* geometry laid before us and investigate in general the conditions under which this planar geometry can be conceived as part of a spatial geometry in which at least the axioms of Groups I–III are all fulfilled.

On the basis of the axioms of Groups I–III it is, as is well known, readily possible to prove the so-called :term:`Desargues's theorem <desarguesscher-satz>`; it is a planar intersection-point theorem. In particular, we take the straight line upon which the points of intersection of corresponding sides of the two triangles are to lie as the “line at infinity,” as one says, and designate the resulting theorem together with its converse simply as Desargues's theorem; this theorem reads as follows:

.. _grundlagen-en-thm-32:

**Theorem 32 (Desargues's Theorem).** If :g:`two triangles <0056.g1:< A B C >; 0056.g1:< A1 B1 C1 >>` lie in a plane in such a way that each pair of :g:`corresponding sides <0056.g1:/ A B /; 0056.g1:/ A1 B1 /; 0056.g1:/ B C /; 0056.g1:/ B1 C1 /; 0056.g1:/ C A /; 0056.g1:/ C1 A1 />` are parallel to one another, then the :g:`lines joining the corresponding vertices <0056.g1:[ O A ]; 0056.g1:[ O B ]; 0056.g1:[ O C ]>` pass through :g:`one and the same point <0056.g1:O>` or are parallel to one another; and conversely:

If :g:`two triangles <0056.g1:< A B C >; 0056.g1:< A1 B1 C1 >>` lie in a plane in such a way that the :g:`lines joining the corresponding vertices <0056.g1:[ O A ]; 0056.g1:[ O B ]; 0056.g1:[ O C ]>` pass through :g:`a point <0056.g1:O>` or are parallel to one another, and if moreover :g:`two pairs of corresponding sides <0056.g1:/ A B /; 0056.g1:/ A1 B1 /; 0056.g1:/ B C /; 0056.g1:/ B1 C1 />` in the triangles are parallel to one another, then the :g:`third sides <0056.g1:/ C A /; 0056.g1:/ C1 A1 />` of the two triangles are also parallel to one another.

.. picture:: 0056.g1.svg
   :alt: Unnumbered Desargues configuration — Two homothetic triangles in perspective from a common point with all three pairs of corresponding sides parallel
   :caption: **Unnumbered figure (Theorem 32).** Affine Desargues configuration: :g:`two perspective triangles <0056.g1:< A B C >; 0056.g1:< A1 B1 C1 >>` with :g:`concurrent vertex rays <0056.g1:[ O A ]; 0056.g1:[ O B ]; 0056.g1:[ O C ]>` from :g:`the center of perspectivity <0056.g1:O>` and pairwise parallel sides.

As already mentioned, Theorem 32 is a consequence of Axioms I–III; in accordance with this fact, the validity of Desargues's theorem in the plane is at all events a *necessary* condition for the geometry of this plane to be conceivable as part of a spatial geometry in which the axioms of Groups I–III are all fulfilled.

We now assume, as in Chapters III and IV, a *planar* geometry in which Axioms I 1–2 and II–IV hold, and suppose a :term:`segment calculus <streckenrechnung>` introduced into it in accordance with § 15: then, as was shown in § 17, to every point of the plane can be assigned a pair of segments :math:`(x, y)` and to every straight line a ratio of three segments :math:`(u : v : w)` in such a way that the linear equation

.. math::

   ux + vy + w = 0

represents the condition for the united position (incidence) of point and straight line. By § 17, the system of all segments in our geometry forms a number domain for which properties 1–16 enumerated in § 13 hold, and we can therefore construct a spatial geometry by means of this number domain in a manner similar to what was done in § 9 or § 12 with the number system :math:`\mathbf{\Omega}` or :math:`\mathbf{\Omega}(t)`, respectively: for this purpose we stipulate that a system of three segments :math:`(x, y, z)` shall represent a point and the ratios of four segments :math:`(u : v : w : r)` shall represent a plane, while straight lines are defined as intersections of two planes; here the linear equation

.. math::

   ux + vy + wz + r = 0

expresses that the point :math:`(x, y, z)` lies in the plane :math:`(u : v : w : r)`. Finally, as regards the order of the points on a straight line, or of the points of a plane with respect to a straight line in it, or finally the order of the points with respect to a plane in space, this is determined by inequalities between segments in an analogous manner to what was done for the plane in § 9.

Since by substituting the value :math:`z = 0` we recover the original planar geometry, we recognize that our planar geometry can be regarded as part of a spatial geometry. Now by the foregoing discussion the validity of Desargues's theorem is a necessary condition for this, and hence it follows that Desargues's theorem must also hold in the assumed planar geometry.

We remark that the fact just established can also be derived directly without difficulty from Theorem 23 in the theory of proportion.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
