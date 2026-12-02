:layout: book
:canonical_id: § 18
:breadcrumb_title: § 18
:order: 18
:folios: 0046, 0047
:page: 40–41
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Introduces Hilbert's planar theory of areas without Archimedes's Axiom, distinguishing equidecomposable polygons (flächengleich) from polygons of equal content (inhaltsgleich) and proving transitivity of both relations in Theorem 24.
:card_image: 0047.g1.svg
:media_style: vector

.. _grundlagen-en-s18:

§ 18: Equidecomposability and Equal Content of Polygons
=======================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

We take as the foundation of the investigations of the present Chapter IV the same axioms as in Chapter III, namely the planar axioms of all groups with the exception of the :term:`Axiom of Archimedes <archimedisches-axiom>`, that is, the axioms I 1–2 and II–IV.

The theory of proportion set forth in Chapter III and the :term:`calculus of segments <streckenrechnung>` introduced there put us in a position to establish :person:`Euclid <euclid>`\ ’s :ref:`theory of areas <euclid:book-i>` by means of the axioms just named—that is, *in the plane and independently of the Axiom of Archimedes*.

Since, by the developments in Chapter III, the theory of proportion rests essentially upon :term:`Pascal's Theorem <pascalscher-satz>` (Theorem 21), the same holds also for the theory of areas; this foundation of the theory of areas appears to me as one of the most remarkable applications of Pascal's Theorem in elementary geometry.

**Explanation.** (:term:`Erklärung <erklaerung>`.) If one joins two points of a polygon :math:`P` by any broken line that runs entirely in the interior of the polygon, two new polygons :math:`P_1` and :math:`P_2` arise whose interior points all lie in the interior of :math:`P`; we say that :math:`P` *decomposes* into :math:`P_1` and :math:`P_2`, or that :math:`P_1` and :math:`P_2` *compose* :math:`P`.

**Definition.** Two polygons are called :term:`equidecomposable <flaechengleich>` (*flächengleich*) if they can be decomposed into a finite number of triangles that are pairwise congruent to one another.

**Definition.** Two polygons are called :term:`of equal content <inhaltsgleich>` (*inhaltsgleich* or *von gleichem Inhalte*) if it is possible to adjoin equidecomposable polygons to them such that the two composite polygons are equidecomposable with each other.

From these definitions it follows immediately: by combining equidecomposable polygons, equidecomposable polygons arise again; and if one removes equidecomposable polygons from equidecomposable polygons, the remaining polygons are of equal content.

Furthermore, the following theorems hold:

.. _grundlagen-en-thm-24:

**Theorem 24.** *If two polygons* :g:`P_1 <0047.g1:P1>` *and* :g:`P_2 <0047.g1:P2>` *are equidecomposable with a third polygon* :g:`P_3 <0047.g1:P3>`, *then they are also equidecomposable with each other. If two polygons are of equal content with a third, then they are of equal content with each other.*

**Proof.** By hypothesis, a decomposition into triangles can be specified both for :g:`P_1 <0047.g1:P1>` and for :g:`P_2 <0047.g1:P2>`, such that to each of these two decompositions there corresponds a decomposition of the polygon :g:`P_3 <0047.g1:P3>` into congruent triangles. When we consider these two decompositions of :g:`P_3 <0047.g1:P3>` simultaneously, in general each triangle of the one decomposition is broken up into polygons by segments belonging to the other decomposition. We now adjoin as many further segments as are needed so that each of these polygons itself decomposes again into triangles (for example splitting intersecting quadrilaterals into triangles such as :g:`4 <0047.g1:t4>` and :g:`5 <0047.g1:t5>`, :g:`8 <0047.g1:t8>` and :g:`9 <0047.g1:t9>`, and :g:`10 <0047.g1:t10>` and :g:`11 <0047.g1:t11>`), and we then transfer the two corresponding triangulations into :g:`P_1 <0047.g1:P1>` and into :g:`P_2 <0047.g1:P2>`; then evidently these two polygons :g:`P_1 <0047.g1:P1>` and :g:`P_2 <0047.g1:P2>` decompose into equally many pairwise congruent triangles (:g:`1 <0047.g1:t1>` through :g:`16 <0047.g1:t16>`) and are therefore by definition equidecomposable with each other.

.. picture:: 0047.g1.svg
   :alt: Fig. 28 — Common-refinement dissection of polygons P1, P2, and P3 into 16 pairwise congruent numbered triangles proving transitivity in Theorem 24
   :caption: **Fig. 28.** Common refinement in :g:`P_3 <0047.g1:P3>` transferred to :g:`P_1 <0047.g1:P1>` and :g:`P_2 <0047.g1:P2>`, partitioning all three polygons into sixteen pairwise congruent triangles (:g:`1 <0047.g1:t1>`, :g:`2 <0047.g1:t2>`, :g:`3 <0047.g1:t3>`, …, :g:`16 <0047.g1:t16>`).

The proof of the second statement of Theorem 24 now follows without difficulty.

We define in the usual manner the concepts: *rectangle*, *base* and *altitude of a parallelogram*, *base* and *altitude of a triangle*.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
