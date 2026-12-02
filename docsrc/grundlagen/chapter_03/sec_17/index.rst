:layout: book
:canonical_id: § 17
:breadcrumb_title: § 17
:order: 17
:folios: 0043, 0044, 0045
:page: 37–39
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Extends the segment calculus with negative and zero segments to build rectangular coordinates, derives linear equations for lines and planes without continuity, and shows how Archimedes's Axiom embeds lines into the real numbers.
:card_image: 0044.g1.svg
:media_style: vector

.. _grundlagen-en-s17:

§ 17: The Equations of Straight Lines and Planes
================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

To the system of :term:`segments <strecke>` considered hitherto we now adjoin a second system of segments of the same kind; we conceive of the segments of the new system as distinguished by a special sign and call them “*negative*” segments, in contradistinction to the “*positive*” segments considered heretofore. If we further introduce the segment :math:`0` determined by a single point, then under suitable stipulations all the rules of calculation for real numbers compiled in § 13 hold in this extended :term:`calculus of segments <streckenrechnung>`. We highlight the following special facts:

* It is always the case that :math:`a \cdot 1 = 1 \cdot a = a`.
* If :math:`ab = 0`, then either :math:`a = 0` or :math:`b = 0`.
* If :math:`a > b` and :math:`c > 0`, then :math:`ac > bc` always follows.

In a plane :math:`\alpha`, we now adopt two straight lines perpendicular to each other through a point :g:`O <0044.g1:O>` as a fixed rectangular coordinate frame (:g:`OX <0044.g1:OX>` and :g:`OY <0044.g1:OY>`), and lay off arbitrary segments :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` from :g:`O <0044.g1:O>` along the two straight lines—namely toward the one side or toward the other side according as the segment :g:`x <0044.g1:x>` or :g:`y <0044.g1:y>` to be laid off is positive or negative; next we erect the perpendiculars :g:`Px <0044.g1:/ P x />` and :g:`Py <0044.g1:/ P y />` at the endpoints of the segments :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` and determine the intersection point :g:`P <0044.g1:P>` of these perpendiculars: the segments :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` are called the *coordinates* of the point :g:`P <0044.g1:P>`; every point of the plane :math:`\alpha` is uniquely determined by its coordinates :math:`x, y`, which may be positive or negative segments or :math:`0`.

.. picture:: 0044.g1.svg
   :alt: Fig. 27 — Rectangular coordinate axes OX and OY with line l through O, C(a, b), and P(x, y) and parallel line l′ intercepting the x-axis at c
   :caption: **Fig. 27.** Coordinate derivation of the linear equations of :g:`l <0044.g1:l>` (:math:`bx - ay = 0`) and its parallel :g:`l′ <0044.g1:l1>` (:math:`bx - ay - bc = 0`).

Let :g:`l <0044.g1:l>` be any straight line in the plane :math:`\alpha` that passes through :g:`O <0044.g1:O>` and through a point :g:`C <0044.g1:C>` with the coordinates :g:`a <0044.g1:a>`, :g:`b <0044.g1:b>` (projected by :g:`Ca <0044.g1:/ C a />` and :g:`Cb <0044.g1:/ C b />`). If then :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` are the coordinates of any point :g:`P <0044.g1:P>` of :g:`l <0044.g1:l>`, we find easily from Theorem 22

.. math::

   a : b = x : y \quad \text{or} \quad bx - ay = 0

as the equation of the straight line :g:`l <0044.g1:l>`. If :g:`l′ <0044.g1:l1>` is a straight line parallel to :g:`l <0044.g1:l>` that cuts off the segment :g:`c <0044.g1:c>` on the :g:`x-axis <0044.g1:OX>`, we arrive at the equation of the straight line :g:`l′ <0044.g1:l1>` by replacing in the equation of the straight line :g:`l <0044.g1:l>` the segment :math:`x` by the segment :math:`x - c`; the desired equation therefore reads

.. math::

   bx - ay - bc = 0.

From these developments we easily infer, in a manner independent of the :term:`Axiom of Archimedes <archimedisches-axiom>`, that every straight line in a plane is represented by a linear equation in the coordinates :math:`x, y`, and conversely every such linear equation represents a straight line whenever its coefficients are segments occurring in the geometry in question.

The corresponding results are proved just as easily in spatial geometry.

The further development of geometry can from this point on proceed by the methods customarily employed in analytic geometry.

Hitherto in this Chapter III we have nowhere used the :term:`Axiom of Archimedes <archimedisches-axiom>`; if we now assume its validity, we can assign real numbers to the points of any straight line in space, and indeed in the following manner.

We select two arbitrary points on the straight line and assign to them the numbers :math:`0` and :math:`1`; then we bisect the segment :math:`01` determined by them and denote the resulting midpoint by :math:`\frac{1}{2}`, further the midpoint of the segment :math:`0\frac{1}{2}` by :math:`\frac{1}{4}`, and so forth; after executing this procedure :math:`n` times, we arrive at a point to which the number :math:`\frac{1}{2^n}` is to be assigned. Now we lay off the segment :math:`0\frac{1}{2^n}` from the point :math:`0`—both toward the side of the point :math:`1` and toward the other side—say :math:`m` times in succession, and assign to the points thus obtained the numerical values :math:`\frac{m}{2^n}` and :math:`-\frac{m}{2^n}`, respectively. From the Axiom of :person:`Archimedes <archimedes>` it can easily be inferred that, on the basis of this assignment, a uniquely determined real number can be associated with every arbitrary point of the straight line, and indeed in such a way that this correspondence possesses the following property: if :math:`A, B, C` are any three points of the straight line, and :math:`\alpha, \beta, \gamma` are respectively the associated real numbers, and :math:`B` lies :term:`between <zwischen>` :math:`A` and :math:`C`, then they always satisfy either the inequality :math:`\alpha < \beta < \gamma` or :math:`\alpha > \beta > \gamma`.

From the developments in Chapter II, § 9, it is evident that for every number belonging to the algebraic number field :math:`\Omega`, there must necessarily exist a point of the straight line to which it is assigned. Whether a point also corresponds to every other real number cannot be decided in general, but depends upon the geometry presented.

On the other hand, it is always possible to extend the original system of points, straight lines, and planes by *“ideal”* or *“irrational”* elements in such a way that upon any straight line of the resulting geometry a point is assigned without exception to every system of three real numbers. By suitable stipulations it can at the same time be achieved that in the extended geometry all the axioms I–V hold. This geometry (extended by the adjunction of the irrational elements) is none other than the ordinary analytic geometry of space.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
