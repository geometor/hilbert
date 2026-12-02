:layout: book
:canonical_id: § 4
:breadcrumb_title: § 4
:order: 4
:folios: 0013, 0014, 0015
:page: 7–9
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: From Axioms I and II alone, Hilbert deduces linear density (Theorem 3), total ordering of any finite collinear point set (Theorem 4), planar separation into half-planes (Theorem 5), half-rays, Jordan separation for simple polygons (Theorem 6), and spatial half-space separation (Theorem 7).
:card_image: 0013.g2.svg
:media_style: vector

.. _grundlagen-en-s4:

§ 4: Consequences of the Axioms of Incidence and Order
======================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

First we deduce without difficulty the following theorems from the linear axioms II 1–4:

.. _grundlagen-en-thm-3:

**Theorem 3.** Between any two points of a straight line there always exist infinitely many points.

.. _grundlagen-en-thm-4:

**Theorem 4.** If any finite number of points of a straight line are given, they can always be ordered in a sequence :g:`A <0013.g2:A>`, :g:`B <0013.g2:B>`, :g:`C <0013.g2:C>`, :g:`D <0013.g2:D>`, :g:`E <0013.g2:E>`, :math:`\dots`, :g:`K <0013.g2:K>` along the line :g:`AK <0013.g2:[ A K ]>` so that :g:`B <0013.g2:B>` lies between :g:`A <0013.g2:A>` :term:`on the one hand <einerseits-andererseits>` and :g:`C <0013.g2:C>`, :g:`D <0013.g2:D>`, :g:`E <0013.g2:E>`, :math:`\dots`, :g:`K <0013.g2:K>` :term:`on the other hand <einerseits-andererseits>`, furthermore :g:`C <0013.g2:C>` lies between :g:`A <0013.g2:A>`, :g:`B <0013.g2:B>` on the one hand and :g:`D <0013.g2:D>`, :g:`E <0013.g2:E>`, :math:`\dots`, :g:`K <0013.g2:K>` on the other hand, then :g:`D <0013.g2:D>` lies between :g:`A <0013.g2:A>`, :g:`B <0013.g2:B>`, :g:`C <0013.g2:C>` on the one hand and :g:`E <0013.g2:E>`, :math:`\dots`, :g:`K <0013.g2:K>` on the other hand, and so forth. Apart from this ordering there exists only the reverse ordering :g:`K <0013.g2:K>`, :math:`\dots`, :g:`E <0013.g2:E>`, :g:`D <0013.g2:D>`, :g:`C <0013.g2:C>`, :g:`B <0013.g2:B>`, :g:`A <0013.g2:A>` possessing the same property.

.. picture:: 0013.g2.svg
   :alt: Fig. 4 — Six collinear points A, B, C, D, E, K linearly ordered along a straight line (Theorem 4).
   :caption: **Fig. 4.** Total linear ordering of finitely many collinear points (Theorem 4).

.. _grundlagen-en-thm-5:

**Theorem 5.** Every straight line :g:`a <0014.g1:a>` lying in a plane :math:`\alpha` separates the remaining points of this plane :math:`\alpha` into two regions of the following character: every point :g:`A <0014.g1:A>` of the one region determines with every point :g:`B <0014.g1:B>` of the other region a segment :g:`AB <0014.g1:/ A B />` within which lies a point of the straight line :g:`a <0014.g1:a>`; on the other hand, any two points :g:`A <0014.g1:A>` and :g:`A' <0014.g1:A1>` of one and the same region determine a segment :g:`AA' <0014.g1:/ A A1 />` that contains no point of :g:`a <0014.g1:a>`.

.. picture:: 0014.g1.svg
   :alt: Fig. 5 — Straight line a separating a plane into two half-planes, with AA' avoiding a and AB crossing a (Theorem 5).
   :caption: **Fig. 5.** Planar separation into two half-planes by a straight line (Theorem 5).

**Explanation.** Let :g:`A <0014.g2:A>`, :g:`A' <0014.g2:A1>`, :g:`O <0014.g2:O>`, :g:`B <0014.g2:B>` be four points of a straight line :g:`a <0014.g2:[ A B ]>` such that :g:`O <0014.g2:O>` lies between :g:`A <0014.g2:A>` and :g:`B <0014.g2:B>`, but not between :g:`A <0014.g2:A>` and :g:`A' <0014.g2:A1>`; then we say: the points :g:`A <0014.g2:A>`, :g:`A' <0014.g2:A1>` lie *in the straight line* :g:`a <0014.g2:[ A B ]>` *on one and the same side of the point* :g:`O <0014.g2:O>`, and the points :g:`A <0014.g2:A>`, :g:`B <0014.g2:B>` lie *in the straight line* :g:`a <0014.g2:[ A B ]>` *on different sides of the point* :g:`O <0014.g2:O>`. All points of the straight line :g:`a <0014.g2:[ A B ]>` lying on one and the same side of :g:`O <0014.g2:O>` are also called a :term:`half-ray <halbstrahl>` emanating from :g:`O <0014.g2:O>`; thus every point of a straight line separates it into two half-rays.

.. picture:: 0014.g2.svg
   :alt: Fig. 6 — Four collinear points A, A', O, B showing A and A' on the same side of O and B on the opposite side.
   :caption: **Fig. 6.** Separation of a straight line into two half-rays by a point O.

Using the notation of Theorem 5, we say: the points :g:`A <0014.g1:A>`, :g:`A' <0014.g1:A1>` lie *in the plane* :math:`\alpha` *on one and the same side of the straight line* :g:`a <0014.g1:a>`, and the points :g:`A <0014.g1:A>`, :g:`B <0014.g1:B>` lie *in the plane* :math:`\alpha` *on different sides of the straight line* :g:`a <0014.g1:a>`.

**Definition.** A system of segments :math:`AB, BC, CD, \dots, KL` is called a *polygonal chain* (*Streckenzug*) connecting the points :math:`A` and :math:`L` with one another; this polygonal chain is also denoted briefly by :math:`ABCD \dots KL`. The points within the segments :math:`AB, BC, CD, \dots, KL`, together with the points :math:`A, B, C, D, \dots, K, L`, are called collectively the *points of the polygonal chain*. If, in particular, the point :math:`L` coincides with the point :math:`A`, the polygonal chain is called a *polygon* and denoted as the polygon :math:`ABCD \dots K`. The segments :math:`AB, BC, CD, \dots, KA` are also called the *sides of the polygon*. The points :math:`A, B, C, D, \dots, K` are called the *vertices of the polygon*. Polygons with :math:`3, 4, \dots, n` vertices are called, respectively, *triangles*, *quadrilaterals*, :math:`\dots`, *n-gons*.

If the vertices of a polygon are all distinct from one another, no vertex of the polygon falls upon a side, and finally no two sides of the polygon have a point in common, then the polygon is called *simple*.

With the aid of Theorem 5 we now arrive without appreciable difficulty at the following theorems:

.. _grundlagen-en-thm-6:

**Theorem 6.** Every simple :g:`polygon <0015.g1:< P1 P2 P3 P4 P5 P6 >>` whose vertices all lie in a plane :math:`\alpha` separates the points of this plane :math:`\alpha` that do not belong to the polygonal chain of the polygon into two regions, an *interior* and an *exterior*, of the following character: if :g:`A <0015.g1:A>` is a point of the interior (*interior point*) and :g:`B <0015.g1:B>` is a point of the exterior (*exterior point*), then every polygonal chain :g:`BA <0015.g1:/ B A />` connecting :g:`A <0015.g1:A>` with :g:`B <0015.g1:B>` has at least one point in common with the :g:`polygon <0015.g1:< P1 P2 P3 P4 P5 P6 >>`; if, on the other hand, :g:`A <0015.g1:A>`, :g:`A' <0015.g1:A1>` are two points of the interior and :g:`B <0015.g1:B>`, :g:`B' <0015.g1:B1>` are two points of the exterior, then there always exist polygonal chains :g:`AA' <0015.g1:/ A A1 />` and :g:`BB' <0015.g1:/ B B1 />` connecting :g:`A <0015.g1:A>` with :g:`A' <0015.g1:A1>` and :g:`B <0015.g1:B>` with :g:`B' <0015.g1:B1>` that have no point in common with the :g:`polygon <0015.g1:< P1 P2 P3 P4 P5 P6 >>`. There exist straight lines in :math:`\alpha` that run wholly in the exterior of the polygon, whereas there is no straight line that runs wholly in the interior of the polygon.\ [#fn_en_s4_1]_

.. picture:: 0015.g1.svg
   :alt: Fig. 7 — Simple six-vertex polygon separating interior points A, A' from exterior points B, B' with crossing segment BA (Theorem 6).
   :caption: **Fig. 7.** Polygonal Jordan separation into interior and exterior regions (Theorem 6).

.. _grundlagen-en-thm-7:

**Theorem 7.** Every plane :math:`\alpha` separates the remaining points of space into two regions of the following character: every point :math:`A` of the one region determines with every point :math:`B` of the other region a segment :math:`AB` within which lies a point of :math:`\alpha`; on the other hand, any two points :math:`A` and :math:`A'` of one and the same region always determine a segment :math:`AA'` that contains no point of :math:`\alpha`.

**Explanation.** Using the notation of Theorem 7, we say: the points :math:`A, A'` lie in space *on one and the same side of the plane* :math:`\alpha`, and the points :math:`A, B` lie in space *on different sides of the plane* :math:`\alpha`.

Theorem 7 expresses the most important facts concerning the ordering of elements in space; these facts are therefore purely consequences of the axioms treated thus far, and no new space axiom was required in Group II.

----

.. rubric:: Footnotes

.. [#fn_en_s4_1] Theorem 6 gives the purely incidence-and-order proof of the polygonal case of :person:`Camille Jordan <jordan>`'s curve separation theorem (:cite:`Jordan 1893 <jordan:1893>`), supplying the interior-exterior separation presupposed tacitly in :ref:`Euclid's Book I <euclid:book-i>` (cf. :ref:`I.Def.14 <euclid:i.def.14>` and :ref:`I.16 <euclid:i.16>`).

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
