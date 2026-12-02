:layout: book
:canonical_id: § 10
:breadcrumb_title: § 10
:order: 10
:folios: 0027, 0028
:page: 21–22
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves the existence of parallels from incidence, order, and congruence alone, and demonstrates the independence of Euclid's Parallel Axiom III via the spherical-interior model of non-Euclidean geometry.
:card_image: ../sec_09/0027.g1.svg
:media_style: vector

.. _grundlagen-en-s10:

§ 10: Independence of the Parallel Axiom (Non-Euclidean Geometry)
=================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Having recognized the :term:`consistency <widerspruchslosigkeit>` of the axioms, it is of interest to investigate whether they are all mutually independent (:term:`mutual independence <unabhaengigkeit>`). In fact, it turns out that *none* of the axioms can be derived by logical inference from the remaining ones.

As regards first the individual axioms of Groups I, II, and IV, it is easy to carry out the proof that the axioms of one and the same group are each independent *among themselves* [#fn_en_s10_1]_.

In our presentation, the axioms of Groups I and II lie at the foundation of the remaining axioms, so that it remains only to demonstrate, for each of Groups III, IV, and V, its independence from the others.

The *first* statement of the :term:`Parallel Axiom <parallelenaxiom>` can be proved from the axioms of Groups I, II, and IV. To see this, we join the given point :math:`A` with an arbitrary point :math:`B` of the straight line :math:`a`. Let :math:`C` be further any other point of the straight line :math:`a`; we then lay off :math:`\angle ABC` upon :math:`AB` at the point :math:`A`, toward that side in the same plane :math:`\alpha` on which the point :math:`C` does not lie. The straight line through :math:`A` thus obtained does not meet the straight line :math:`a`. Indeed, suppose it intersected :math:`a` at the point :math:`D`, and let us assume, say, that :math:`B` lies between :math:`C` and :math:`D`; then we could find upon :math:`a` a point :math:`D'` such that :math:`B` lies between :math:`D` and :math:`D'` and moreover

.. math::

   AD \equiv BD'

holds. By the congruence of the triangles :math:`ABD` and :math:`BAD'`, the congruence

.. math::

   \angle ABD \equiv \angle BAD'

would follow; and since the angles :math:`ABD'` and :math:`ABD` are supplementary angles, it would then follow with regard to Theorem 12 that the angles :math:`BAD` and :math:`BAD'` must also be supplementary angles; yet by Theorem 1 this is not the case.

The *second* statement of the :term:`Parallel Axiom III <parallelenaxiom>` is independent of the remaining axioms; this is shown most simply in the well-known manner as follows. One selects the points, straight lines, and planes of the ordinary geometry constructed in § 9, insofar as they run within the interior of a fixed sphere, by themselves as elements of a spatial geometry, and mediates the congruences of this geometry through those linear transformations of the ordinary geometry that carry the fixed sphere into itself. Under suitable stipulations, one recognizes that in this *“non-Euclidean”* geometry all the axioms hold except the :ref:`Euclidean Axiom III <euclid:i.post.5>`; and since the possibility of ordinary geometry was proved in § 9, the possibility of non-Euclidean geometry now follows as well.

----

.. rubric:: Footnotes

.. [#fn_en_s10_1] Cf. my lectures on :person:`Euclidean <euclid>` geometry (winter semester 1898/99), which were lithographed for my students from an elaboration prepared by :person:`Dr. von Schaper <schaper>`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
