:layout: book
:canonical_id: § 23
:breadcrumb_title: § 23
:order: 23
:subtitle: Unprovability of Desargues's Theorem in the Plane Without the Congruence Axioms
:folios: 0057, 0058, 0059, 0060, 0061
:page: 51–55
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: An explicit planar geometry satisfying incidence, order, parallels, and linear congruence where Desargues's theorem fails (Theorem 33).
:card_image: 0059.g1.svg
:media_style: vector

.. _grundlagen-en-s23:

§ 23
====

We now investigate the question whether :term:`Desargues's theorem <desarguesscher-satz>` can also be proved in planar geometry without the aid of the :term:`congruence axioms <congruenz>`, and thereby arrive at the following result:

.. _grundlagen-en-thm-33:

.. enunciation::

   **Theorem 33.** *There exists a planar geometry in which Axioms* I 1–2, II–III, IV 1–5, V—*that is, all linear and planar axioms with the exception of the congruence axiom* IV 6—*are fulfilled, whereas Desargues's theorem* (Theorem 32) *does* **not** *hold. Desargues's theorem therefore cannot be deduced from the axioms named alone: its proof necessarily requires either the spatial axioms or all of the congruence axioms.*

**Proof.** In ordinary planar geometry, the possibility of which has already been recognized in Chapter II, § 9, we choose any two mutually perpendicular straight lines as coordinate axes :g:`X <0059.g1:X>`, :g:`Y <0059.g1:Y>` and imagine an :g:`ellipse <0059.g1:E>` constructed about the origin :g:`O <0059.g1:O>` of this coordinate system as center with semi-axes :g:`1 <0059.g1:A10>` and :g:`1/2 <0059.g1:B05>`; finally, we denote by :g:`F <0059.g1:F>` the point lying on the positive :g:`X <0059.g1:X>`-axis at the distance :math:`\frac{3}{2}` from :g:`O <0059.g1:O>`.

We now consider the totality of all circles that intersect the :g:`ellipse <0059.g1:E>` in four real points—distinct or coincident in any manner—and seek to determine among all points lying on these circles that point on the positive :g:`X <0059.g1:X>`-axis which is farthest removed from the origin. To this end we start from an arbitrary circle that cuts the ellipse in four points and meets the positive :g:`X <0059.g1:X>`-axis at a point :g:`C <0060.g1:C>`. We then imagine this circle rotated about the point :g:`C <0060.g1:C>` in such a way that two or more of the four points of intersection coalesce into a single point :g:`A <0060.g1:A>` while the remaining ones stay real. Let the resulting tangent circle then be enlarged in such a way that the point :g:`A <0060.g1:A>` always remains a point of tangency with the ellipse; by doing so we necessarily arrive at a circle that either touches the ellipse at a further point :g:`B <0060.g1:B>` or has four-point contact with the ellipse at :g:`A <0060.g1:A>`, and that moreover meets the positive :g:`X <0059.g1:X>`-axis at a point farther out than :g:`C <0060.g1:C>`. The farthest point sought will therefore be found among those points cut out on the positive :g:`X <0059.g1:X>`-axis by the doubly tangent circles running outside the ellipse. Now the doubly tangent circles running outside the ellipse all lie symmetrically with respect to the :g:`Y <0059.g1:Y>`-axis, as is readily seen. Let :g:`a`, :g:`b` be the coordinates of any point of the ellipse: then an easy calculation shows that the circle tangent at this point and symmetric with respect to the :g:`Y <0059.g1:Y>`-axis cuts off on the positive :g:`X <0059.g1:X>`-axis the segment

.. math::

   x = |\sqrt{1 + 3b^2}|.

The largest possible value of this expression occurs for :math:`b = \frac{1}{2}` and is thus equal to :math:`\frac{1}{2}|\sqrt{7}|`. Since the point on the :g:`X <0059.g1:X>`-axis denoted above by :g:`F <0059.g1:F>` has abscissa :math:`\frac{3}{2} > \frac{1}{2}|\sqrt{7}|`, it follows *that among the circles meeting the ellipse four times, there is certainly none that passes through the point* :g:`F <0059.g1:F>`.

We now construct a new planar geometry in the following manner. As points of the new geometry we take the points of the :g:`XY <0059.g1:X; 0059.g1:Y>`-plane; as straight lines of the new geometry we take unchanged those straight lines of the :g:`XY <0059.g1:X; 0059.g1:Y>`-plane that :g:`touch <0059.g1:g_tan>` or :g:`do not meet <0059.g1:g_ext>` the fixed :g:`ellipse <0059.g1:E>`. If, on the other hand, :g:`g <0059.g1:g>` is a straight line of the :g:`XY <0059.g1:X; 0059.g1:Y>`-plane that meets the :g:`ellipse <0059.g1:E>` in two points :g:`P <0059.g1:P>` and :g:`Q <0059.g1:Q>`, we construct a :g:`circle <0059.g1:c_PQ>` through :g:`P <0059.g1:P>`, :g:`Q <0059.g1:Q>`, and the fixed point :g:`F <0059.g1:F>`; as follows from what was proved above, this circle has no further point in common with the ellipse. In place of the portion of the straight line :g:`g <0059.g1:g>` lying inside the ellipse between :g:`P <0059.g1:P>` and :g:`Q <0059.g1:Q>`, we now imagine substituted that :g:`arc PQ <0059.g1:/ P Q />` of the newly constructed circle which runs between :g:`P <0059.g1:P>` and :g:`Q <0059.g1:Q>` inside the ellipse. We take the composite line (*Linienzug*) consisting of the two infinite portions of the straight line :g:`g <0059.g1:g>` issuing from :g:`P <0059.g1:P>` and :g:`Q <0059.g1:Q>` together with the circular arc :g:`PQ <0059.g1:/ P Q />` just constructed as a straight line of the new geometry to be formed.

.. picture:: 0059.g1.svg
   :alt: Fig. 36 — Hilbert's 1899 non-Desarguesian ellipse-refraction plane with ellipse x² + 4y² = 1, point F = (3/2, 0), unrefracted tangent and exterior lines, and secants refracted inside the ellipse along circumcircles through F
   :caption: **Fig. 36.** Hilbert's 1899 :term:`non-Desarguesian <nicht-desarguessche-geometrie>` ellipse-refraction model: secant :g:`g <0059.g1:g>` meeting :g:`ellipse E <0059.g1:E>` at :g:`P <0059.g1:P>` and :g:`Q <0059.g1:Q>` is replaced internally by the circular arc :g:`PQ <0059.g1:/ P Q />` of the :g:`circle <0059.g1:c_PQ>` through :g:`P <0059.g1:P>`, :g:`Q <0059.g1:Q>`, and :g:`F <0059.g1:F>`.

If we imagine the corresponding composite lines constructed for all straight lines of the :g:`XY <0059.g1:X; 0059.g1:Y>`-plane, there arises a system of composite lines which, conceived as straight lines of a geometry, evidently satisfy Axioms I 1–2 and III. Upon stipulating the natural order for the points and straight lines in our new geometry, we immediately recognize that Axioms II also hold.

Furthermore, we call two segments :g:`AB <0060.g1:/ A B />` and :g:`A'B' <0060.g1:/ A1 B1 />` congruent in our new geometry if the composite line running between :g:`A <0060.g1:A>` and :g:`B <0060.g1:B>` has the same natural length as the composite line running between :g:`A' <0060.g1:A1>` and :g:`B' <0060.g1:B1>`.

Finally, we require a stipulation regarding the congruence of angles. Whenever neither vertex of the angles to be compared lies on the :g:`ellipse <0060.g1:E>`, we call two angles congruent to one another if they are equal in the ordinary sense. In the other case we make the following stipulation. Let the points :g:`A <0060.g1:A>`, :g:`B <0060.g1:B>`, :g:`C <0060.g1:C>` lie in this order on one straight line of our new geometry, and the points :g:`A′ <0060.g1:A1>`, :g:`B′ <0060.g1:B1>`, :g:`C′ <0060.g1:C1>` in this order on another; let :g:`D <0060.g1:D>` be a point outside the straight line :g:`ABC <0060.g1:/ A B /; 0060.g1:/ B C />` and :g:`D′ <0060.g1:D1>` a point outside the straight line :g:`A′B′C′ <0060.g1:/ A1 B1 /; 0060.g1:/ B1 C1 />`: then for the angles between these straight lines in our new geometry, the congruences

.. math::

   \sphericalangle ABD \equiv \sphericalangle A'B'D' \quad \text{and} \quad \sphericalangle CBD \equiv \sphericalangle C'B'D'

shall hold whenever the natural angles between the corresponding composite lines in ordinary geometry satisfy the proportion

.. math::

   \sphericalangle ABD : \sphericalangle CBD = \sphericalangle A'B'D' : \sphericalangle C'B'D'.

Under these stipulations, Axioms IV 1–5 and V are also valid.

.. picture:: 0060.g1.svg
   :alt: Fig. 37 — Angle congruence stipulation comparing interior vertex B (rays BA, BC, BD) with ellipse-boundary vertex B′ (refracted line A′B′C′ and ray B′D′) via proportional natural angles
   :caption: **Fig. 37.** Angle congruence at ellipse-boundary vertex :g:`B′ <0060.g1:B1>` compared against interior vertex :g:`B <0060.g1:B>`: :g:`∠ABD <0060.g1:< A B D )>` corresponds to :g:`∠A′B′D′ <0060.g1:< A1 B1 D1 )>` and :g:`∠CBD <0060.g1:< C B D )>` corresponds to :g:`∠C′B′D′ <0060.g1:< C1 B1 D1 )>`.

To see that Desargues's theorem does not hold in our newly constructed geometry, we consider the following three ordinary straight lines in the :g:`XY <0061.g1:X; 0061.g1:Y_eucl>`-plane: the :g:`X-axis <0061.g1:X>`, the :g:`Y-axis <0061.g1:Y_eucl>`, and the :g:`straight line <0061.g1:gD_eucl>` joining the two :g:`ellipse <0061.g1:E>` points :g:`(3/5, 2/5) <0061.g1:Q>` and :g:`(−3/5, −2/5) <0061.g1:P>`. Since these three ordinary straight lines pass through the origin :g:`O <0061.g1:O>`, we can easily specify two triangles whose vertices lie respectively on those three straight lines, whose corresponding sides run pairwise parallel to one another, and which all lie outside the :g:`ellipse <0061.g1:E>`. Since the :g:`composite lines <0061.g1:X; 0061.g1:Y; 0061.g1:gD>` arising from the three straight lines just named—as Fig. 38 shows and as one readily confirms by calculation—do not meet in a single point, it follows that Desargues's theorem certainly does not hold in the new planar geometry for the two triangles just constructed.

.. picture:: 0061.g1.svg
   :alt: Fig. 38 — Non-concurrency counterexample to Desargues's theorem: refracted X-axis, refracted Y-axis, and refracted diagonal through (±3/5, ±2/5) fail to meet at a common point inside the ellipse
   :caption: **Fig. 38.** Failure of Desargues's theorem: the :g:`X-axis <0061.g1:X>`, the refracted :g:`Y-axis <0061.g1:Y>`, and the refracted :g:`diagonal <0061.g1:gD>` through :g:`(3/5, 2/5) <0061.g1:Q>` and :g:`(−3/5, −2/5) <0061.g1:P>` (refraction circles through :g:`F <0061.g1:F>`) fail to concur.

The planar geometry we have constructed serves at the same time as an example of a planar geometry in which Axioms I 1–2, II–III, IV 1–5, V hold, and which nevertheless *cannot* be conceived as part of a spatial geometry.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
