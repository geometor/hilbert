:layout: book
:canonical_id: § 24
:breadcrumb_title: § 24
:order: 24
:folios: 0061, 0062, 0063
:page: 55–57
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Introduces a congruence-free segment calculus on two intersecting axes and a unit line using only planar incidence, order, and parallel axioms (I 1–2, II–III), defining segment equality, addition, and multiplication by parallel projections.
:card_image: 0062.g1.svg
:media_style: vector

.. _grundlagen-en-s24:

§ 24. Introduction of a Segment Calculus Without Congruence Axioms Based on Desargues's Theorem
===============================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

In order to recognize completely the significance of :term:`Desargues's theorem <desarguesscher-satz>` (Theorem 32), we take as our foundation a planar geometry in which Axioms I 1–2, II–III—that is, all the planar axioms of the first three axiom groups—are valid, and we introduce into this geometry, *independently* of the :term:`congruence axioms <congruenz>`, a new :term:`segment calculus <streckenrechnung>` in the following manner.

We adopt in the plane two fixed straight lines :g:`OE <0062.g1:[ O E ]>` and :g:`OE′ <0062.g1:[ O E1 ]>` intersecting at the point :g:`O <0062.g1:O>`, and henceforth we calculate only with such :term:`segments <strecke>` whose initial point is :g:`O <0062.g1:O>` and whose endpoints lie upon one of these two fixed straight lines. We also designate the point :g:`O <0062.g1:O>` alone as a segment and call it the segment :math:`0`, in symbols

.. math::

   OO = 0 \quad \text{or} \quad 0 = OO.

Let :g:`E <0062.g1:E>` and :g:`E′ <0062.g1:E1>` each be a definite point on the fixed straight lines through :g:`O <0062.g1:O>`; then we designate the two segments :g:`OE <0062.g1:/ O E />` and :math:`OE'` as the segments :math:`1`, in symbols:

.. math::

   OE = OE' = 1 \quad \text{or} \quad 1 = OE = OE'.

We call the straight line :g:`EE′ <0062.g1:/ E E1 />` briefly the *unit line* (*Einheitsgerade*). Further, if :g:`A <0062.g1:A>` and :g:`A′ <0062.g1:A1>` are points on the straight lines :g:`OE <0062.g1:[ O E ]>` and :g:`OE′ <0062.g1:[ O E1 ]>` respectively, and the joining line :g:`AA′ <0062.g1:/ A A1 />` runs parallel to :g:`EE′ <0062.g1:/ E E1 />`, we call the segments :g:`OA <0062.g1:/ O A />` and :math:`OA'` equal to one another, in symbols:

.. math::

   OA = OA' \quad \text{or} \quad OA' = OA.

To define first the sum of the segments :math:`a =` :g:`OA <0062.g1:/ O A />` and :math:`b =` :g:`OB <0062.g1:/ O B />`, construct :g:`AA′ <0062.g1:/ A A1 />` parallel to the unit line :g:`EE′ <0062.g1:/ E E1 />`, and draw through :g:`A′ <0062.g1:A1>` a :g:`parallel <0062.g1:/ A1 A2 />` to :g:`OE <0062.g1:[ O E ]>` and through :g:`B <0062.g1:B>` a :g:`parallel <0062.g1:/ B A2 />` to :g:`OE′ <0062.g1:[ O E1 ]>`. Let these two parallels intersect at :g:`A″ <0062.g1:A2>`. Finally, draw through :g:`A″ <0062.g1:A2>` a :g:`parallel <0062.g1:/ C C1 />` to the unit line :g:`EE′ <0062.g1:/ E E1 />`; let it meet the fixed straight lines :g:`OE <0062.g1:[ O E ]>` and :g:`OE′ <0062.g1:[ O E1 ]>` at :g:`C <0062.g1:C>` and :g:`C′ <0062.g1:C1>`: then :math:`c =` :g:`OC <0062.g1:/ O C />` :math:`= OC'` is called the *sum* of the segment :math:`a =` :g:`OA <0062.g1:/ O A />` with the segment :math:`b =` :g:`OB <0062.g1:/ O B />`, in symbols:

.. math::

   c = a + b \quad \text{or} \quad a + b = c.

.. picture:: 0062.g1.svg
   :alt: Fig. 39 — Affine Desarguesian segment addition c = a + b along intersecting axes OE and OE′ using unit line EE′ and parallels AA′ ∥ EE′ ∥ CC′, A′A″ ∥ OE, BA″ ∥ OE′
   :caption: **Fig. 39.** Affine definition of segment addition :math:`c = a + b` along axes :g:`OE <0062.g1:[ O E ]>` and :g:`OE′ <0062.g1:[ O E1 ]>` via unit line :g:`EE′ <0062.g1:/ E E1 />`.

To define the product of a segment :math:`a =` :g:`OA <0063.g1:/ O A />` into a segment :math:`b =` :g:`OB <0063.g1:/ O B />`, we make use of exactly the construction given in § 15, except that in place of the sides of the right angle there enter here the two fixed straight lines :g:`OE <0063.g1:[ O E ]>` and :g:`OE′ <0063.g1:[ O E1 ]>`. The construction is accordingly as follows. Determine on :g:`OE′ <0063.g1:[ O E1 ]>` the point :g:`A′ <0063.g1:A1>` so that :g:`AA′ <0063.g1:/ A A1 />` is parallel to the unit line :g:`EE′ <0063.g1:/ E E1 />`, join :g:`E <0063.g1:E>` with :g:`A′ <0063.g1:A1>`, and draw through :g:`B <0063.g1:B>` a :g:`parallel <0063.g1:/ B C1 />` to :g:`EA′ <0063.g1:/ E A1 />`; if this parallel meets the fixed straight line :g:`OE′ <0063.g1:[ O E1 ]>` at the point :g:`C′ <0063.g1:C1>`, then :math:`c =` :g:`OC′ <0063.g1:/ O C1 />` is called the *product* of the segment :math:`a =` :g:`OA <0063.g1:/ O A />` into the segment :math:`b =` :g:`OB <0063.g1:/ O B />`, in symbols:

.. math::

   c = ab \quad \text{or} \quad ab = c.

.. picture:: 0063.g1.svg
   :alt: Fig. 40 — Affine Desarguesian segment multiplication c = ab along axes OE and OE′ with AA′ ∥ EE′ and BC′ ∥ EA′
   :caption: **Fig. 40.** Affine definition of segment multiplication :math:`c = ab` along axes :g:`OE <0063.g1:[ O E ]>` and :g:`OE′ <0063.g1:[ O E1 ]>` with :g:`AA′ <0063.g1:/ A A1 />` :math:`\parallel` :g:`EE′ <0063.g1:/ E E1 />` and :g:`BC′ <0063.g1:/ B C1 />` :math:`\parallel` :g:`EA′ <0063.g1:/ E A1 />`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
