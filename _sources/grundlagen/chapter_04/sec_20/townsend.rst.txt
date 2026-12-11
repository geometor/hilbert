:layout: book
:type: translation
:language: en
:canonical_id: § 20 (Townsend 1902)
:breadcrumb_title: § 20 (1902)
:order: 20
:folios: 0049, 0050, 0051, 0052
:page: 43–46
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s20:

§ 20: The Measure of Area of Triangles and Polygons
===================================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

**Definition.**  If in a triangle :g:`ABC <0049.g1:< A B C >>`, having the sides :g:`a <0049.g1:a>`, :g:`b <0049.g1:b>`, :g:`c <0049.g1:c>`, we construct the two altitudes :g:`h_a = AD <0049.g1:ha>`, :g:`h_b = BE <0049.g1:hb>`, then, according to theorem 22, it follows from the similarity of the triangles :g:`BCE <0049.g1:< B C E >>` and :g:`ACD <0049.g1:< A C D >>`, that we have the proportion

.. math::

   a: h_b = b: ha;

that is, we have

.. math::

   a \cdot h_a = b \cdot h_b.

.. picture:: 0049.g1.svg
   :alt: Fig. 31 — Triangle ABC with altitudes ha = AD and hb = BE
   :caption: **Fig. 31.**

This shows that the product of the base and the corresponding altitude of a triangle is the same whichever side is selected as the base. The half of this product of the base and the altitude of a triangle :g:`Δ` is called the *measure of area of the triangle* :g:`Δ` and we denote it by :math:`F(\Delta)`. A segment joining a vertex of a triangle with a point of the opposite side is called *a transversal.* A transversal divides the given triangle into two others having the same altitude and having bases which lie in the same straight line. Such a decomposition is called a *transversal decomposition of the triangle.*

.. _grundlagen-townsend-thm-29:

.. enunciation::

   **Theorem 29.** If a triangle :g:`Δ <0050.g2:Delta>` is decomposed by means of arbitrary straight lines into a finite number of triangles :g:`Δ_k`, then the measure of area of :g:`Δ <0050.g2:Delta>` is equal to the sum of the measures of area of the separate triangles :g:`Δ_k`.

**Proof.** From the distributive law of our algebra of segments, it follows immediately that the measure of area of an arbitrary triangle is equal to the sum of the measures of area of two such triangles as arise from any transversal decomposition of the given triangle. The repeated application of this proposition shows that the measure of area of any triangle is equal to the sum of the measures of area of all the triangles arising by applying the transversal decomposition an arbitrary number of times in succession.

.. picture:: 0050.g1.svg
   :alt: Fig. 32 — Iterated transversal subdivisions of a triangle
   :caption: **Fig. 32.**

In order to establish the corresponding proof for an arbitrary decomposition of the triangle :g:`Δ <0050.g2:Delta>` into the triangles :g:`Δ_k`, draw from the vertex :g:`A <0050.g2:A>` of the given triangle :g:`Δ <0050.g2:Delta>` a transversal through each of the points of division of the required decomposition; that is to say, draw a transversal through each vertex of the triangles :g:`Δ_k`. By means of these transversals, the given triangle :g:`Δ` is decomposed into certain triangles :g:`Δ_t`. Each of these triangles :g:`Δ_t` is broken up by the segments which determined this decomposition into certain triangles and quadrilaterals. If, now, in each of the quadrilaterals, we draw a diagonal, then each triangle :g:`Δ_t` is decomposed into certain other triangles :g:`Δ_{ts}`.

.. picture:: 0050.g2.svg
   :alt: Fig. 33 — Transversal fan from vertex A refining an arbitrary triangulation
   :caption: **Fig. 33.**

We shall now show that the decomposition into the triangles :g:`Δ_{ts}` is for the triangles :g:`Δ_t`, as well as for the triangles :g:`Δ_k`, nothing else than a series of transversal decompositions. In fact, it is at once evident that any decomposition of a triangle into partial triangles may always be affected by a series of transversal decompositions, providing, in this decomposition, points of division do not exist within the triangle, and further, that at least one side of the triangle remains free from points of division.

We easily see that these conditions hold for the triangles :g:`Δ_t`. In fact, the interior of each of these triangles, as also one side, namely, the side opposite the point :g:`A <0050.g2:A>`, contains no points of division.

Likewise, for each of the triangles :g:`Δ_k`, the decomposition into :g:`Δ_{ts}` is reducible to transversal decompositions. Let us consider a triangle :g:`Δ_k`. Among the transversals of the triangle :g:`Δ` emanating from the point :g:`A <0050.g2:A>`, there is always a definite one to be found which either coincides with a side of :g:`Δ_k`, or which itself divides :g:`Δ_k` into two triangles. In the first case, the side in question always remains free from further points of division by the decomposition into the triangles :g:`Δ_{ts}`. In the second case, the segment of the transversal contained within the triangle :g:`Δ_k` is a side of the two triangles arising from the division, and this side certainly remains free from further points of division.

According to the considerations set forth at the beginning of this demonstration, the measure of area :math:`F(\Delta)` of the triangle :g:`Δ` is equal to the sum of the measures of area :math:`F(\Delta_t)` of all the triangles :g:`Δ_t` and this sum is in turn equal to the sum of all the measures of area :math:`F(\Delta_{ts})`. However, the sum of the measures of area :math:`F(\Delta_k)` of all the triangles :g:`Δ_k` is also equal to the sum of the measures of area :math:`F(\Delta_{ts})`. Consequently, we have finally that the measure of area :math:`F(\Delta)` is also equal to the sum of all the measures of area :math:`F(\Delta_k)`, and with this conclusion our demonstration is completed.

**Definition.** If we define the measure of area :math:`F(P)` of a polygon as the sum of the measures of area of all the triangles into which the polygon is, by a definite decomposition, divided, then upon the basis of theorem 29 and by a process of reasoning similar to that which we have employed in § 18 to prove theorem 24, we know that the measure of area of a polygon is independent of the manner of decomposition into triangles and, consequently, is definitely determined by the polygon itself. From this we obtain, by aid of theorem 29, the result that *polygons of equal area have also equal measures of area*.

Furthermore, if :g:`P` and :g:`Q` are two polygons of equal content, then there must exist, according to the above definition, two other polygons :g:`P'` and :g:`Q'` of equal area, such that the polygon composed of :g:`P` and :g:`P'` shall be of equal area with the polygon formed by combining the polygons :g:`Q` and :g:`Q'`. From the two equations

.. math::

   \begin{aligned}
   F(P+P') &= F(Q + Q') \\
   F(P') &= F(Q'),
   \end{aligned}

we easily deduce the equation

.. math::

   F(P) = F(Q);

that is to say, *polygons of equal content have also equal measure of area*.

From this last statement, we obtain immediately the proof of theorem 28. If we denote the equal bases of the two triangles by :g:`g` and the corresponding altitudes by :g:`h` and :g:`h'`, respectively, then we may conclude from the assumed equality of content of the two triangles that they must also have equal measures of area; that is to say, it follows that

.. math::

   \frac{1}{2}gh = \frac{1}{2}gh'

and, consequently, dividing by :math:`\frac{1}{2}g`, we get

.. math::

   h = h',

which is the statement made in theorem 28.

.. toctree::
   :hidden:

   de
   summary
   notes
