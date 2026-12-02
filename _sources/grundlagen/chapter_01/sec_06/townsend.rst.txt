:layout: book
:type: translation
:language: en
:canonical_id: § 6 (Townsend 1902)
:breadcrumb_title: § 6 (1902)
:order: 6
:folios: 0016, 0017, 0018
:page: 10–12
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s6:

§ 6: Group IV: Axioms of Congruence
===================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

The axioms of this group define the idea of congruence or displacement.

Segments stand in a certain relation to one another which is described by the word “*congruent*.”

**IV, 1.** *If* :math:`A`, :math:`B` *are two points on a straight line* :math:`a`, *and if* :math:`A'` *is a point upon the same or another straight line* :math:`a'`, *then, upon a given side of* :math:`A'` *on the straight line* :math:`a'`, *we can always find one and only one point* :math:`B'` *so that the segment* :math:`AB` (*or* :math:`BA`) *is congruent to the segment* :math:`A'B'`. *We indicate this relation by writing*

.. math::

   AB\equiv A'B'.

*Every segment is congruent to itself; that is, we always have*

.. math::

   AB\equiv AB.

We can state the above axiom briefly by saying that every segment can be *laid off* upon a given side of a given point of a given straight line in one and and only one way.

**IV, 2.** *If a segment* :math:`AB` *is congruent to the segment* :math:`A'B'` *and also to the segment* :math:`A''B''`, *then the segment* :math:`A'B'` *is congruent to the segment* :math:`A''B''`; *that is, if* :math:`AB \equiv A'B'` *and* :math:`AB \equiv A''B''`, *then* :math:`A'B' \equiv A''B''`.

**IV, 3.** *Let* :math:`AB` *and* :math:`BC` *be two segments of a straight line* :math:`a` *which have no points in common aside from the point* :math:`B`, *and, furthermore, let* :math:`A'B'` *and* :math:`B'C'` *be two segments of the same or of another straight line* :math:`a'` *having, likewise, no point other than* :math:`B'` *in common. Then, if* :math:`AB \equiv A'B'` *and* :math:`BC \equiv B'C'`, *we have* :math:`AC \equiv A'C'`.

.. picture:: 0017.g1.svg
   :alt: Fig. 8 — Two straight lines a and a' carrying collinear congruent segments AB, BC and A'B', B'C' (Axiom IV, 3).
   :caption: **Fig. 8.**

**Definitions**. Let :math:`\alpha` be any arbitrary plane and :math:`h`, :math:`k` any two distinct half-rays lying in :math:`\alpha` and emanating from the point :math:`O` so as to form a part of two different straight lines. We call the system formed by these two half-rays :math:`h`, :math:`k` an *angle* and represent it by the symbol :math:`\angle(h, k)` or :math:`\angle(k, h)`. From axioms II, 1–5, it follows readily that the half-rays :math:`h` and :math:`k`, taken together with the point :math:`O`, divide the remaining points of the plane :math:`\alpha` into two regions having the following property: If :math:`A` is a point of one region and :math:`B` a point of the other, then every broken line joining :math:`A` and :math:`B` either passes through :math:`O` or has a point in common with one of the half-rays :math:`h`, :math:`k`. If, however, :math:`A`, :math:`A'` both lie within the same region, then it is always possible to join these two points by a broken line which neither passes through :math:`O` nor has a point in common with either of the half-rays :math:`h`, :math:`k`. One of these two regions is distinguished from the other in that the segment joining any two points of this region lies entirely within the region. The region so characterised is called the *interior of the angle* :math:`(h,k)`. To distinguish the other region from this, we call it the *exterior of the angle* :math:`(h,k)`. The half rays :math:`h` and :math:`k` are called the *sides of the angle*, and the point :math:`O` is called the *vertex of the angle*.

**IV, 4.** *Let an angle* :math:`(h,k)` *be given in the plane* :math:`\alpha` *and let a straight line* :math:`a'` *be given in a plane* :math:`\alpha'`. *Suppose also that, in the plane* :math:`\alpha'`, *a definite side of the straight line* :math:`a'` *be assigned. Denote by* :math:`h'` *a half-ray of the straight line* :math:`a'` *emanating from a point* :math:`O'` *of this line. Then in the plane* :math:`\alpha'` *there is one and only one half-ray* :math:`k'` *such that the angle* :math:`(h,k)`, *or* :math:`(k,h)`, *is congruent to the angle* :math:`(h',k')` *and at the same time all interior points of the angle* :math:`(h',k')` *lie upon the given side of* :math:`a'`. *We express this relation by means of the notation*

.. math::

   \angle (h,k) \equiv \angle (h',k')

*Every angle is congruent to itself; that is,*

.. math::

   \angle (h,k) \equiv \angle (h,k)

*or*

.. math::

   \angle (h,k) \equiv \angle (k,h)

We say, briefly, that every angle in a given plane can be *laid off* upon a given side of a given half-ray in one and only one way.

**IV, 5.** *If the angle* :math:`(h,k)` *is congruent to the angle* :math:`(h',k')` *and to the angle* :math:`(h'',k'')`, *then the angle* :math:`(h',k')` *is congruent to the angle* :math:`(h'',k'')`; *that is to say, if* :math:`\angle (h, k) \equiv \angle (h', k')` *and* :math:`\angle (h, k) \equiv \angle (h'',k'')`, *then* :math:`\angle (h',k') \equiv \angle (h'',k'')`.

Suppose we have given a triangle :math:`ABC`. Denote by :math:`h`, :math:`k` the two half-rays emanating from :math:`A` and passing respectively through :math:`B` and :math:`C`. The angle :math:`(h,k)` is then said to be the angle included by the sides :math:`AB` and :math:`AC`, or the one opposite to the side :math:`BC` in the triangle :math:`ABC`. It contains all of the interior points of the triangle :math:`ABC` and is represented by the symbol :math:`\angle BAC`, or by :math:`\angle A`.

**IV, 6.** *If, in the two triangles* :math:`ABC` *and* :math:`A'B'C'` *the congruences*

.. math::

   AB \equiv A'B', \: AC \equiv A'C', \: \angle BAC \equiv \angle B'A'C'

*hold, then the congruences*

.. math::

   \angle ABC \equiv \angle A'B'C' \quad \text{and} \quad \angle ACB \equiv \angle A'C'B'

*also hold.*

Axioms IV, 1–3 contain statements concerning the congruence of segments of a straight line only. They may, therefore, be called the *linear* axioms of group IV. Axioms IV, 4, 5 contain statements relating to the congruence of angles. Axiom IV, 6 gives the connection between the congruence of segments and the congruence of angles. Axioms IV, 4–6 contain statements regarding the elements of plane geometry and may be called the *plane* axioms of group IV.

.. toctree::
   :hidden:

   de
   summary
   notes
