:layout: book
:canonical_id: § 6
:breadcrumb_title: § 6
:order: 6
:folios: 0016, 0017, 0018
:page: 10–12
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Axiom Group IV replaces Euclidean superposition with six relational axioms of congruence—three linear axioms for segment transport and addition (IV 1–3), two for angle transport and transitivity (IV 4–5), and Axiom IV 6 linking segments and angles in triangles.
:card_image: 0017.g1.svg
:media_style: vector

.. _grundlagen-en-s6:

§ 6: Axiom Group IV: Axioms of Congruence
=========================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

The axioms of this group define the concept of :term:`congruence <congruenz>` or of motion.\ [#fn_en_s6_1]_

**Explanation.** Segments stand in certain mutual relations to one another, for the description of which the word “congruent” serves us in particular.

**IV 1.** If :math:`A, B` are two points upon a straight line :math:`a`, and :math:`A'` is a point upon the same or another straight line :math:`a'`, then on a given side of the straight line :math:`a'` from :math:`A'` one can always find one and only one point :math:`B'` such that the segment :math:`AB` (or :math:`BA`) is congruent to the segment :math:`A'B'`, in symbols:

.. math::

   AB \equiv A'B'.

Every segment is congruent to itself; that is, we always have

.. math::

   AB \equiv AB.

We also say more briefly that every segment can be *laid off* in a uniquely determined manner from a given point upon a given side of a given straight line.

**IV 2.** If a segment :math:`AB` is congruent both to the segment :math:`A'B'` and to the segment :math:`A''B''`, then :math:`A'B'` is also congruent to the segment :math:`A''B''`; that is, if :math:`AB \equiv A'B'` and :math:`AB \equiv A''B''`, then :math:`A'B' \equiv A''B''` as well.

**IV 3.** Let :g:`AB <0017.g1:/ A B />` and :g:`BC <0017.g1:/ B C />` be two segments without common points upon the straight line :g:`a <0017.g1:a>`, and furthermore let :g:`A'B' <0017.g1:/ A1 B1 />` and :g:`B'C' <0017.g1:/ B1 C1 />` be two segments upon the same or another straight line :g:`a' <0017.g1:a1>` likewise without common points; if then :g:`AB <0017.g1:/ A B />` :math:`\equiv` :g:`A'B' <0017.g1:/ A1 B1 />` and :g:`BC <0017.g1:/ B C />` :math:`\equiv` :g:`B'C' <0017.g1:/ B1 C1 />`, then we always have :g:`AC <0017.g1:/ A C />` :math:`\equiv` :g:`A'C' <0017.g1:/ A1 C1 />` as well.

.. picture:: 0017.g1.svg
   :alt: Fig. 8 — Two straight lines a and a' carrying collinear points A, B, C and A', B', C' illustrating segment addition (Axiom IV 3).
   :caption: **Fig. 8.** Addition of adjacent collinear congruent segments (Axiom IV 3).

**Definition.** Let :math:`\alpha` be an arbitrary plane, and let :math:`h, k` be any two distinct :term:`half-rays <halbstrahl>` in :math:`\alpha` emanating from a point :math:`O` and belonging to different straight lines. The system of these two half-rays :math:`h, k` we call an *angle* and denote by :math:`\angle(h, k)` or :math:`\angle(k, h)`. From Axioms II 1–5 it is easily inferred that the half-rays :math:`h` and :math:`k`, taken together with the point :math:`O`, separate the remaining points of the plane :math:`\alpha` into two regions of the following character: if :math:`A` is a point of the one region and :math:`B` is a point of the other, then every polygonal chain connecting :math:`A` with :math:`B` either passes through :math:`O` or has at least one point in common with :math:`h` or :math:`k`; if, on the other hand, :math:`A, A'` are points of the same region, then there always exists a polygonal chain connecting :math:`A` with :math:`A'` that passes neither through :math:`O` nor through any point of the half-rays :math:`h, k`. One of these two regions is distinguished from the other in that every segment connecting any two points of this distinguished region lies wholly within it; this distinguished region shall be called the *interior* of the angle :math:`(h, k)`, in distinction from the other region, which shall be called the *exterior* of the angle :math:`(h, k)`. The half-rays :math:`h, k` are called the *sides* of the angle, and the point :math:`O` is called the *vertex* of the angle.

**IV 4.** Let an angle :math:`\angle(h, k)` in a plane :math:`\alpha` and a straight line :math:`a'` in a plane :math:`\alpha'`, together with a definite side of :math:`a'` in :math:`\alpha'`, be given. Let :math:`h'` denote a half-ray of the straight line :math:`a'` emanating from a point :math:`O'`: then in the plane :math:`\alpha'` there exists one and only one half-ray :math:`k'` such that the angle :math:`(h, k)` (or :math:`(k, h)`) is congruent to the angle :math:`(h', k')` and at the same time all interior points of the angle :math:`(h', k')` lie on the given side of :math:`a'`, in symbols:

.. math::

   \angle(h, k) \equiv \angle(h', k').

Every angle is congruent to itself; that is, we always have

.. math::

   \angle(h, k) \equiv \angle(h, k).

We also say briefly that every angle can be *laid off* in a uniquely determined manner in a given plane upon a given side of a given half-ray.

**IV 5.** If an angle :math:`(h, k)` is congruent both to the angle :math:`(h', k')` and to the angle :math:`(h'', k'')`, then the angle :math:`(h', k')` is also congruent to the angle :math:`(h'', k'')`; that is, if :math:`\angle(h, k) \equiv \angle(h', k')` and :math:`\angle(h, k) \equiv \angle(h'', k'')`, then we always have :math:`\angle(h', k') \equiv \angle(h'', k'')`.

**Explanation.** Let a triangle :math:`ABC` be given; we denote the two half-rays emanating from :math:`A` and passing through :math:`B` and :math:`C` by :math:`h` and :math:`k` respectively. The angle :math:`(h, k)` is then called the angle of triangle :math:`ABC` *included by the sides* :math:`AB` *and* :math:`AC`, or *opposite the side* :math:`BC`; it contains in its interior all interior points of triangle :math:`ABC` and is denoted by :math:`\angle BAC` or :math:`\angle A`.

**IV 6.** If for two triangles :math:`ABC` and :math:`A'B'C'` the congruences

.. math::

   AB \equiv A'B', \quad AC \equiv A'C', \quad \angle BAC \equiv \angle B'A'C'

hold, then the congruences

.. math::

   \angle ABC \equiv \angle A'B'C' \quad \text{and} \quad \angle ACB \equiv \angle A'C'B'

are always fulfilled as well.

Axioms IV 1–3 contain statements solely concerning the congruence of segments on straight lines; they shall therefore be called the *linear* axioms of Group IV. Axioms IV 4, 5 contain statements concerning the congruence of angles. Axiom IV 6 forms the link between the concepts of congruence of segments and of angles. Axioms IV 4–6\ [#fn_en_s6_2]_ contain statements concerning the elements of plane geometry and shall therefore be called the *plane* axioms of Group IV.

----

.. rubric:: Footnotes

.. [#fn_en_s6_1] Group IV (renumbered Group III in editions from 1903 onward) replaces :person:`Euclid <euclid>`'s physical superposition (:term:`ἐφαρμόζειν <epharmozein>`, :ref:`Common Notion 4 <euclid:i.cn.4>`) with static relational axioms: IV 1 corresponds to segment construction (:ref:`Euclid I.2 <euclid:i.2>`, :ref:`I.3 <euclid:i.3>`), IV 2 and IV 5 to :ref:`Common Notion 1 <euclid:i.cn.1>`, IV 3 to :ref:`Common Notion 2 <euclid:i.cn.2>`, the angle definition to :ref:`I.Def.8 <euclid:i.def.8>`, IV 4 to angle construction (:ref:`Euclid I.23 <euclid:i.23>`), and IV 6 to the base-angle core of SAS (:ref:`Euclid I.4 <euclid:i.4>`).
.. [#fn_en_s6_2] The 1899 Teubner print inadvertently reads “Die Axiome IV 3–6” here; since IV 1–3 were just classified as the linear axioms of Group IV, the plane axioms of Group IV are IV 4–6 (as corrected in subsequent editions).

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
