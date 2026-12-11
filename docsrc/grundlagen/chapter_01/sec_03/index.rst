:layout: book
:canonical_id: § 3
:breadcrumb_title: § 3
:order: 3
:subtitle: Axiom Group II: Axioms of Order
:folios: 0012, 0013
:page: 6–7
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Linear ordering of points through the relation 'between', line segments, and Pasch's planar separation axiom.
:card_image: 0012.g1.svg
:media_style: vector

.. _grundlagen-en-s3:

§ 3
===

The axioms of this group\ [#fn_en_s3_1]_ define the concept “:term:`between <zwischen>`” and, on the basis of this concept, make possible the :term:`ordering <anordnung>` of points upon a straight line, in a plane, and in space.

**Explanation.** The points of a straight line stand in certain mutual relations to one another, for the description of which the word “:term:`between <zwischen>`” serves us in particular.

**II 1.** If :g:`A <0012.g1:A>`, :g:`B <0012.g1:B>`, :g:`C <0012.g1:C>` are points of a straight line :g:`AC <0012.g1:[ A C ]>`, and :g:`B <0012.g1:B>` lies between :g:`A <0012.g1:A>` and :g:`C <0012.g1:C>`, then :g:`B <0012.g1:B>` also lies between :g:`C <0012.g1:C>` and :g:`A <0012.g1:A>`.

.. picture:: 0012.g1.svg
   :alt: Fig. 1 — Three collinear points A, B, C on a straight line with B between A and C (Axiom II 1).
   :caption: **Fig. 1.** Symmetry of linear betweenness (Axiom II 1).

**II 2.** If :g:`A <0012.g2:A>` and :g:`C <0012.g2:C>` are two points of a straight line :g:`AD <0012.g2:[ A D ]>`, then there always exists at least one point :g:`B <0012.g2:B>` that lies between :g:`A <0012.g2:A>` and :g:`C <0012.g2:C>`, and at least one point :g:`D <0012.g2:D>` such that :g:`C <0012.g2:C>` lies between :g:`A <0012.g2:A>` and :g:`D <0012.g2:D>`.

.. picture:: 0012.g2.svg
   :alt: Fig. 2 — Four collinear points A, B, C, D on a straight line with B between A and C, and C between A and D (Axiom II 2).
   :caption: **Fig. 2.** Linear density and prolongation (Axiom II 2).

**II 3.** Among any three points of a straight line, there is always one and only one that lies between the other two.

**II 4.**\ [#fn_en_s3_2]_ Any four points :g:`A <0012.g1:A>`, :g:`B <0012.g1:B>`, :g:`C <0012.g1:C>`, :g:`D <0012.g2:D>` of a straight line can always be ordered so that :g:`B <0012.g1:B>` lies between :g:`A <0012.g1:A>` and :g:`C <0012.g1:C>` and also between :g:`A <0012.g1:A>` and :g:`D <0012.g2:D>`, and furthermore :g:`C <0012.g1:C>` lies between :g:`A <0012.g1:A>` and :g:`D <0012.g2:D>` and also between :g:`B <0012.g1:B>` and :g:`D <0012.g2:D>`.

**Definition.** The system of two points :g:`A <0012.g1:A>` and :g:`B <0012.g1:B>` lying upon a straight line :g:`a <0013.g1:a>` we call a :term:`segment <strecke>` and denote by :g:`AB <0012.g1:/ A B />` or :g:`BA <0012.g1:/ A B />`. The points between :g:`A <0012.g1:A>` and :g:`B <0012.g1:B>` are called *points of the segment* :g:`AB <0012.g1:/ A B />`, or are also said to lie *within* the segment :g:`AB <0012.g1:/ A B />`; all remaining points of the straight line :g:`a <0013.g1:a>` are said to lie *outside* the segment :g:`AB <0012.g1:/ A B />`. The points :g:`A <0012.g1:A>`, :g:`B <0012.g1:B>` are called the *endpoints* of the segment :g:`AB <0012.g1:/ A B />`.

**II 5.** Let :g:`A <0013.g1:A>`, :g:`B <0013.g1:B>`, :g:`C <0013.g1:C>` be three points not lying in a straight line, and let :g:`a <0013.g1:a>` be a straight line in the plane :g:`ABC <0013.g1:< A B C >>` that meets none of the points :g:`A <0013.g1:A>`, :g:`B <0013.g1:B>`, :g:`C <0013.g1:C>`: if the straight line :g:`a <0013.g1:a>` passes through a point within the segment :g:`AB <0013.g1:/ A B />`, then it always passes either through a point of the segment :g:`BC <0013.g1:/ B C />` or through a point of the segment :g:`AC <0013.g1:/ A C />`.\ [#fn_en_s3_3]_

.. picture:: 0013.g1.svg
   :alt: Fig. 3 — Triangle ABC cut by straight line a passing through segment AB and exiting through segment BC (Pasch's Axiom II 5).
   :caption: **Fig. 3.** Pasch's planar separation axiom (Axiom II 5).

Axioms II 1–4 contain statements solely concerning points on a straight line and shall therefore be called the *linear axioms of Group II*; Axiom II 5 contains a statement concerning the elements of plane geometry and shall therefore be called the *plane axiom of Group II*.

----

.. rubric:: Footnotes

.. [#fn_en_s3_1] These axioms were first thoroughly investigated by :person:`M. Pasch <pasch>` in his :cite:`*Vorlesungen über neuere Geometrie* <pasch:1882>`, Leipzig 1882. In particular, Axiom II 5 (:term:`Pasch's Axiom <pasch-axiom>`) originates with :person:`M. Pasch <pasch>`.
.. [#fn_en_s3_2] In 1902 :person:`E. H. Moore <moore>` (:cite:`Moore 1902 <moore:1902>`) proved that Axiom II 4 is deducible from the remaining axioms of Groups I and II; Hilbert retained it here in the 1899 first edition and later converted it into a theorem.
.. [#fn_en_s3_3] Group II formalizes the betweenness and planar separation properties left implicit in :person:`Euclid <euclid>`'s *Elements*—for example in :ref:`Euclid I.1 <euclid:i.1>`, :ref:`I.10 <euclid:i.10>`, and :ref:`I.16 <euclid:i.16>`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
