:layout: book
:type: translation
:language: en
:canonical_id: § 15 (Townsend 1902)
:breadcrumb_title: § 15 (1902)
:order: 15
:folios: 0038, 0039, 0040, 0041
:page: 32–35
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s15:

§ 15: An Algebra of Segments, Based Upon Pascal's Theorem
=========================================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

Pascal's theorem, which was demonstrated in the last section, puts us in a position to introduce into geometry a method of calculating with segments, in which all of the rules for calculating with real numbers remain valid without any modification.

Instead of the word “congruent” and the sign :math:`\equiv`, we make use, in the algebra of segments, of the word “equal” and the sign :math:`=`.

If :g:`A`, :g:`B`, :g:`C` are three points of a straight line and if :g:`B` lies between :g:`A` and :g:`C`, then we say that :math:`c = AC` is the *sum* of the two segments :math:`a=AB` and :math:`b=BC`. We indicate this by writing

.. math::

   c=a+b.

.. picture:: 0039.g1.svg
   :alt: Segment addition c = a + b
   :caption: Segment addition :math:`c = a + b`.

The segments :g:`a <0039.g1:a>` and :g:`b <0039.g1:b>` are said to be smaller than c, which fact we indicate by writing

.. math::

   a<c,\ b<c.

On the other hand, :g:`c <0039.g1:c>` is said to be larger than :g:`a <0039.g1:a>` and :g:`b <0039.g1:b>`, and we indicate this by writing

.. math::

   c>a,\ c>b.

From the linear axioms of congruence (axioms IV, 1–3), we easily see that, for the above definition of addition of segments, the associative law

.. math::

   a+(b+c)=(a+b)+c,

as well as the commutative law

.. math::

   a+b = b+a

is valid.

In order to define geometrically the product of two segments :g:`a <0039.g2:a>` and :g:`b <0039.g2:b>`, we shall make use of the following construction. Select any convenient segment, which, having been selected, shall remain constant throughout the discussion, and denote the same by :g:`1 <0039.g2:1>`. Upon the one side of a right angle, lay off from the vertex :g:`O <0039.g2:O>` the segment :g:`1 <0039.g2:1>` and also the segment :g:`b <0039.g2:b>`. Then, from :g:`O <0039.g2:O>` lay off upon the other side of the right angle the segment :g:`a <0039.g2:a>`. Join the extremities of the segments :g:`1 <0039.g2:1>` and :g:`a <0039.g2:a>` by a straight line, and from the extremity of :g:`b <0039.g2:b>` draw a line parallel to this straight line. This parallel will cut off from the other side of the right angle :g:`a <0039.g2:a>` segment :g:`c <0039.g1:c>`. We call this segment :g:`c <0039.g1:c>` the *product* of the segments :g:`a <0039.g2:a>` and :g:`b <0039.g2:b>`, and indicate this relation by writing

.. math::

   c=ab.

.. picture:: 0039.g2.svg
   :alt: Fig. 21 — Geometric definition of segment product c = ab
   :caption: **Fig. 21.**

We shall now demonstrate that, for this definition of the multiplication of segments, the *commutative* law

.. math::

   ab=ba

holds. For this purpose, we construct in the above manner the product :g:`ab <0040.g1:ab>`. Furthermore, lay off from :math:`0` upon the first side (I) of the right angle the segment :g:`a <0040.g1:a>` and upon the other side (II) the segment :g:`b <0040.g1:bv>`. Connect by a straight line the extremity of the segment :g:`1 <0040.g1:1>` with the extremity of :g:`b <0040.g1:bv>`, situated on II, and draw through the endpoint of :g:`a <0040.g1:a>`, on I, a line parallel to this straight line. This parallel will determine, by its intersection with the side II, the segment :math:`ba`. But, because the two dotted lines are, by Pascal's theorem, parallel, the segment :math:`ba` just found coincides with the segment :g:`ab <0040.g1:ab>` previously constructed, and our proposition is established.

.. picture:: 0040.g1.svg
   :alt: Fig. 22 — Proof of the commutative law ab = ba
   :caption: **Fig. 22.**

In order to show that the *associative* law

.. math::

   a(bc)=(ab)c

holds for the multiplication of segments, we construct first of all the segment :math:`d=be`, then :g:`da <0040.g2:da>`, after that the segment :g:`e=ba <0040.g2:e>`, and finally :math:`ec`. By virtue of Pascal's theorem, the extremities of the segments :g:`da <0040.g2:da>` and :math:`ec` coincide, as may be clearly seen from figure 24.

.. picture:: 0040.g2.svg
   :alt: Fig. 23 — Proof of the associative law a(bc) = (ab)c
   :caption: **Fig. 23.**

If now we apply the commutative law which we have just demonstrated, we obtain the above formula, which expresses the associative law for the multiplication of two segments.

Finally, *the distributive* law

.. math::

   a(b+c) = ab+ac

also holds for our algebra of segments. In order to demonstrate this, we construct the segments, :g:`ab <0041.g1:ab>`, :g:`ac <0041.g1:ac>`,

and :g:`a(b+c) <0041.g1:abc>`, and draw through the extremity of the segment :g:`c <0041.g1:c>` (Fig. 25) a straight line parallel to the other side of the right angle. From the congruence of the two right-angled triangles which are shaded in the figure and the application of the theorem relating to the equality of the opposite sides of a parallelogram, the desired result follows.

.. picture:: 0041.g1.svg
   :alt: Fig. 24 — Proof of the distributive law a(b + c) = ab + ac
   :caption: **Fig. 24.**

If :g:`b <0039.g1:b>` and :g:`c <0039.g1:c>` are any two arbitrary segments, there is always a segment :g:`a <0039.g1:a>` to be found such that :math:`c=ab`. This segment :g:`a <0039.g1:a>` is denoted by :math:`\frac{c}{b}` and is called the *quotient* of :g:`c <0039.g1:c>` by :g:`b <0039.g1:b>`.

.. toctree::
   :hidden:

   de
   summary
   notes
