:layout: book
:canonical_id: § 20
:breadcrumb_title: § 20
:order: 20
:folios: 0049, 0050, 0051, 0052
:page: 43–46
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Defines the measure of area F(Delta) of a triangle in the segment calculus, proves finite additivity under arbitrary triangulations via chains of transversal splits (Theorem 29), and proves Theorem 28 without Archimedes's Axiom.
:card_image: 0049.g1.svg
:media_style: vector

.. _grundlagen-en-s20:

§ 20: The Measure of Area of Triangles and Polygons
===================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

**Definition.** If in a triangle :g:`ABC <0049.g1:< A B C >>` with sides :g:`a <0049.g1:a>`, :g:`b <0049.g1:b>`, :g:`c <0049.g1:c>` we construct the two altitudes :g:`h_a = AD <0049.g1:ha>` and :g:`h_b = BE <0049.g1:hb>`, then from the similarity of the right-angled triangles :g:`BCE <0049.g1:< B C E >>` (with right angle :g:`∠BEC <0049.g1:< B E C )>`) and :g:`ACD <0049.g1:< A C D >>` (with right angle :g:`∠ADC <0049.g1:< A D C )>`) there follows by Theorem 22 the proportion

.. math::

   a : h_b = b : h_a, \quad \text{that is,} \quad a h_a = b h_b;

.. picture:: 0049.g1.svg
   :alt: Fig. 31 — Triangle ABC with sides a, b, c and perpendicular altitudes ha = AD and hb = BE proving invariance of base times altitude
   :caption: **Fig. 31.** Invariance of base-times-altitude in :g:`triangle ABC <0049.g1:< A B C >>`: :g:`a <0049.g1:a>` · :g:`h_a <0049.g1:ha>` = :g:`b <0049.g1:b>` · :g:`h_b <0049.g1:hb>`.

consequently, in every triangle the product of a base and its corresponding altitude is independent of which side of the triangle one chooses as base. Half the product of base and altitude of a triangle :math:`\Delta` shall be called the :term:`measure of area <flaechenmass>` (*Flächenmass*) of the triangle :math:`\Delta` and shall be denoted by :math:`F(\Delta)`.

**Explanation.** (:term:`Erklärung <erklaerung>`.) A segment that joins a vertex of a triangle with a point of the opposite side is called a :g:`transversal <0050.g1:/ V0 T1 />`; it decomposes the triangle into two triangles with a common altitude whose bases fall on the same straight line; such a decomposition shall be called a *transversal decomposition* of the triangle.

.. _grundlagen-en-thm-29:

**Theorem 29.** *If a triangle* :math:`\Delta` *is decomposed by arbitrary straight lines in any way into some finite number of triangles* :math:`\Delta_k`, *then the measure of area of the triangle* :math:`\Delta` *is always equal to the sum of the measures of area of all the triangles* :math:`\Delta_k`.

**Proof.** From the distributive law in our :term:`calculus of segments <streckenrechnung>` it follows immediately that the measure of area of an arbitrary triangle is equal to the sum of the measures of area of two triangles arising from that triangle through any :g:`transversal decomposition <0050.g1:/ V0 T1 />`. Repeated application of this fact shows that the measure of area of any triangle is also equal to the sum of the measures of area of all the :g:`triangles <0050.g1:D1>` that arise from the given triangle when one carries out arbitrarily many :g:`transversal decompositions <0050.g1:/ V0 T2 />` in succession.

.. picture:: 0050.g1.svg
   :alt: Fig. 32 — Chain of seven iterated transversal subdivisions of a triangle into eight subtriangles illustrating finite additivity of area measure
   :caption: **Fig. 32.** Iterated transversal decompositions splitting a triangle into eight subtriangles (:g:`first <0050.g1:D1>`, :g:`second <0050.g1:D2>`, :g:`third <0050.g1:D3>`, :g:`fourth <0050.g1:D4>`, :g:`fifth <0050.g1:D5>`, :g:`sixth <0050.g1:D6>`, :g:`seventh <0050.g1:D7>`, and :g:`eighth <0050.g1:D8>` subtriangles).

Now, to carry out the corresponding proof for an arbitrary decomposition of the triangle :g:`Δ <0050.g2:Delta>` into triangles :math:`\Delta_k`, we draw from the one vertex :g:`A <0050.g2:A>` of the triangle :g:`Δ <0050.g2:Delta>` a :g:`transversal <0050.g2:ray1>` through every division point of the decomposition—that is, through every vertex of the triangles :math:`\Delta_k`; by these :g:`transversals <0050.g2:ray2>` the triangle :g:`Δ <0050.g2:Delta>` decomposes into certain triangles :g:`Δ_t <0050.g2:Dt1>`. Each of these triangles :g:`Δ_t <0050.g2:Dt2>` is decomposed by the dividing segments of the given decomposition into certain triangles and quadrilaterals. If we further construct a :g:`diagonal <0050.g2:diag1>` in each of the quadrilaterals, then each triangle :math:`\Delta_t` decomposes into certain triangles :math:`\Delta_{ts}`. We shall now show that the decomposition into triangles :math:`\Delta_{ts}` signifies nothing other than a chain of transversal decompositions both for the triangles :math:`\Delta_t` and for the triangles :math:`\Delta_k`.

.. picture:: 0050.g2.svg
   :alt: Fig. 33 — Common refinement of an arbitrary triangulation of triangle Delta via dashed transversal fan rays from vertex A and dotted quadrilateral diagonals
   :caption: **Fig. 33.** Transversal fan rays (:g:`first <0050.g2:ray1>`, :g:`second <0050.g2:ray2>`, :g:`third <0050.g2:ray3>`, :g:`fourth <0050.g2:ray4>`) from vertex :g:`A <0050.g2:A>` and dotted quadrilateral diagonals refining an arbitrary triangulation of :g:`Δ <0050.g2:Delta>` into triangles :math:`\Delta_{ts}`.

Indeed, first it is clear that every decomposition of a triangle into partial triangles can always be effected by a sequence of transversal decompositions whenever in the decomposition no division points lie in the interior of the triangle and, moreover, at least one side of the triangle remains free of division points.

Now, for the triangles :math:`\Delta_t`, our assertion is evident from the circumstance that for each of them the interior as well as one side—namely the side opposite to the point :g:`A <0050.g2:A>`—is free of further division points.

Yet for every :math:`\Delta_k` as well, the decomposition into :math:`\Delta_{ts}` is reducible to transversal decompositions. For if we consider a triangle :math:`\Delta_k`, there will be among the transversals emanating from :g:`A <0050.g2:A>` in the triangle :g:`Δ <0050.g2:Delta>` a definite transversal into which either a side of :math:`\Delta_k` falls or which itself decomposes the triangle :math:`\Delta_k` into two triangles. In the first case, the side of the triangle :math:`\Delta_k` in question remains entirely free of further division points under the decomposition into triangles :math:`\Delta_{ts}`; in the latter case, the segment of that transversal running in the interior of the triangle :math:`\Delta_k` is a side in both resulting triangles which certainly remains free of further division points under the partition into triangles :math:`\Delta_{ts}`.

By the consideration set forth at the beginning of this proof, the measure of area :math:`F(\Delta)` of the triangle :math:`\Delta` is equal to the sum of all measures of area :math:`F(\Delta_t)` of the triangles :math:`\Delta_t`, and this sum is equal to the sum of all measures of area :math:`F(\Delta_{ts})`. On the other hand, the sum over the measures of area :math:`F(\Delta_k)` of all triangles :math:`\Delta_k` is also equal to the sum of all measures of area :math:`F(\Delta_{ts})`; and from this it finally follows that the measure of area :math:`F(\Delta)` is also equal to the sum of all measures of area :math:`F(\Delta_k)`. With this the proof of Theorem 29 is completely established.

**Definition.** If we define the :term:`measure of area <flaechenmass>` :math:`F(P)` of a polygon as the sum of the measures of area of all triangles into which it decomposes under a definite decomposition, we recognize on the basis of Theorem 29, by a line of reasoning similar to that which we applied in § 18 in proving Theorem 24, that the measure of area of a polygon is independent of the manner of decomposition into triangles and is consequently uniquely determined by the polygon alone. From this definition we derive by means of Theorem 29 the fact that *equidecomposable polygons have equal measure of area*.

Furthermore, if :math:`P` and :math:`Q` are two polygons :term:`of equal content <inhaltsgleich>`, then by the definition there must exist two :term:`equidecomposable <flaechengleich>` polygons :math:`P'` and :math:`Q'` such that the polygon composed of :math:`P` and :math:`P'` turns out to be equidecomposable with the polygon composed of :math:`Q` and :math:`Q'`. From the two equations

.. math::

   F(P + P') = F(Q + Q'), \quad F(P') = F(Q')

we easily infer

.. math::

   F(P) = F(Q),

that is, *polygons of equal content have equal measure of area*.

From the latter fact we derive immediately the proof of Theorem 28. For if we denote the equal base of the two triangles by :math:`g`, and their corresponding altitudes by :math:`h` and :math:`h'`, then from the assumed equality of content of the two triangles we infer that they must also have equal measure of area, that is, it follows that

.. math::

   \frac{1}{2}gh = \frac{1}{2}gh',

and consequently, upon division by :math:`\frac{1}{2}g`,

.. math::

   h = h';

this is the statement of Theorem 28.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
