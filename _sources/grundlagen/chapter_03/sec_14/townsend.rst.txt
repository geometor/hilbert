:layout: book
:type: translation
:language: en
:canonical_id: § 14 (Townsend 1902)
:breadcrumb_title: § 14 (1902)
:order: 14
:folios: 0034, 0035, 0036, 0037, 0038
:page: 28–32
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s14:

§ 14: Demonstration of Pascal's Theorem
=======================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

In this and the following chapter, we shall take as the basis of our discussion all of the plane axioms with the exception of the axiom of Archimedes; that is to say, the axioms I, 1–2 and II–IV. In the present chapter, we propose, by aid of these axioms, to establish :ref:`Euclid's theory of proportion <euclid:book-v>`; that is, *we shall establish it for the plane and that independently of the axiom of Archimedes*.

For this purpose, we shall first demonstrate a proposition which is a special case of the well known theorem of Pascal usually considered in the theory of conic sections, and which we shall hereafter, for the sake of brevity, refer to simply as Pascal's theorem. This theorem may be stated as follows:

.. picture:: 0034.g1.svg
   :alt: Fig. 16 — Affine Pascal configuration on two intersecting lines
   :caption: **Fig. 16.**

.. _grundlagen-townsend-thm-21:

**Theorem 21.** (Pascal's theorem.) Given the two sets of points :g:`A <0034.g1:A>`, :g:`B <0034.g1:B>`, :g:`C <0034.g1:C>` and :g:`A' <0034.g1:A1>`, :g:`B' <0034.g1:B1>`, :g:`C' <0034.g1:C1>` so situated respectively upon two intersecting straight lines that none of them fall at the intersection of these lines. If :g:`CB' <0034.g1:/ C B1 />` is parallel to :g:`BC' <0034.g1:/ B C1 />` and :g:`CA' <0034.g1:/ C A1 />` is also parallel to :g:`AC' <0034.g1:/ A C1 />`, then :g:`BA' <0034.g1:/ B A1 />` is parallel to :g:`AB' <0034.g1:/ A B1 />`. [#fn1]_

In order to demonstrate this theorem, we shall first introduce the following notation. In a right triangle, the base :g:`a <0035.g1:a>` is uniquely determined by the hypotenuse :g:`c <0035.g1:c>` and the base angle :g:`α <0035.g1:alpha>` included by :g:`a <0035.g1:a>` and :g:`c <0035.g1:c>`.  We will express this fact briefly by writing

.. math::

   a=\alpha c.

Hence, the symbol :math:`\alpha c` always represents a definite segment, providing :g:`c <0035.g1:c>` is any given segment whatever and :g:`α <0035.g1:alpha>` is any given acute angle.

.. picture:: 0035.g1.svg
   :alt: Fig. 17 — Right triangle defining a = αc
   :caption: **Fig. 17.**

Furthermore, if :g:`c <0035.g1:c>` is any arbitrary segment and :g:`α <0035.g1:alpha>`, :g:`β <0035.g2:< B A D )>` are any two acute angles whatever, then the two segments :math:`\alpha \beta c` and :math:`\beta \alpha c` are always congruent; that is, we have

.. math::

   \alpha \beta c = \beta \alpha c,

and, consequently, the symbols :g:`α <0035.g2:< B A C )>` and :g:`β <0035.g2:< B A D )>` are interchangeable.

In order to prove this statement, we take the segment :math:`c = AB`, and with :g:`A <0035.g2:A>` as a vertex lay off upon the one side of this segment the angle :g:`α <0035.g2:< B A C )>` and upon the other the angle :g:`β <0035.g2:< B A D )>`. Then, from the point :g:`B <0035.g2:B>`, let fall upon the opposite sides of the :g:`α <0035.g2:< B A C )>` and :g:`β <0035.g2:< B A D )>` the perpendiculars :g:`BC <0035.g2:/ B C />` and :g:`BD <0035.g2:/ B D />`, respectively. Finally, join :g:`C <0035.g2:C>` with :g:`D <0035.g2:D>` and let fall from :g:`A <0035.g2:A>` the perpendicular :g:`AE <0035.g2:/ A E />` upon :g:`CD <0035.g2:/ C D />`.

.. picture:: 0035.g2.svg
   :alt: Fig. 18 — Cyclic-quadrilateral construction proving αβc = βαc
   :caption: **Fig. 18.**

Since the two angles :g:`ACB <0035.g2:< A C B )>` and :g:`ADB <0035.g2:< A D B )>` are right angles, the four points :g:`A <0035.g2:A>`, :g:`B <0035.g2:B>`, :g:`C <0035.g2:C>`, :g:`D <0035.g2:D>` are situated upon a circle. Consequently, the angles :g:`ACD <0035.g2:< A C D )>` and :g:`ABD <0035.g2:< A B D )>`, being inscribed in the same segment of the circle, are congruent. But the angles :g:`ACD <0035.g2:< A C D )>` and :g:`CAE <0035.g2:< C A E )>`, taken together, make a right angle, and the same is true of the two angles :g:`ABD <0035.g2:< A B D )>` and :g:`BAD <0035.g2:< B A D )>`. Hence, the two angles :g:`CAE <0035.g2:< C A E )>` and :g:`BAD <0035.g2:< B A D )>` are also congruent; that is to say,

.. math::

   \angle CAE \equiv \beta

and, therefore,

.. math::

   \angle DAE \equiv \alpha.

From these considerations, we have immediately the following congruences of segments:

.. math::

   \begin{array}{rclrcl}
   \beta c & \equiv & AD, & \alpha c & \equiv & AC, \\
   \alpha \beta c & \equiv & \alpha(AD) \equiv AE, & \beta \alpha c & \equiv & \beta(AC) \equiv AE. \\
   \end{array}

From these, the validity of the congruence in question follows.

Returning now to the figure in connection with Pascal's theorem, denote the intersection of the two given straight lines by :g:`O <0036.g1:O>` and the segments :g:`OA <0036.g1:[ O a ]>`, :g:`OB`, :g:`OC`, :g:`OA' <0036.g1:[ O c1 ]>`, :g:`OB'`, :g:`OC'`, :g:`CB' <0034.g1:/ C B1 />`, :g:`BC' <0034.g1:/ B C1 />`, :g:`CA' <0034.g1:/ C A1 />`, :g:`AC' <0034.g1:/ A C1 />`, :g:`BA' <0034.g1:/ B A1 />`, :g:`AB' <0034.g1:/ A B1 />` by :g:`a <0036.g1:a>`, :g:`b <0036.g1:b>`, :g:`c <0036.g1:c>`, :g:`a' <0036.g1:a1>`, :g:`b' <0036.g1:b1>`, :g:`c' <0036.g1:c1>`, :g:`l <0036.g1:l>`, :g:`l^* <0036.g1:l>`, :g:`m <0036.g1:m>`, :g:`m^* <0036.g1:m>`, :g:`n <0036.g1:n>`, :g:`n^* <0036.g1:n>`, respectively.

.. picture:: 0036.g1.svg
   :alt: Fig. 19 — Labeled Pascal configuration with intersection point O
   :caption: **Fig. 19.**

Let fall from the point :g:`O <0036.g1:O>` a perpendicular upon each of the segments :g:`l <0036.g1:l>`, :g:`m <0036.g1:m>`, :g:`n <0036.g1:n>`. The perpendicular to :g:`l <0036.g1:l>` will form with the straight lines :g:`OA <0036.g1:[ O a ]>` and :g:`OA' <0036.g1:[ O c1 ]>` acute angles, which we shall denote by :math:`\lambda'` and :math:`\lambda`, respectively. Likewise, the perpendiculars to :g:`m <0036.g1:m>` and :g:`n <0036.g1:n>` form with these same lines :g:`OA <0036.g1:[ O a ]>` and :g:`OA' <0036.g1:[ O c1 ]>` acute angles, which we shall denote by :math:`\mu'`, :math:`\mu` and :math:`\nu'`, :math:`\nu`, respectively. If we now express, as indicated above, each of these perpendiculars in terms of the hypotenuse and base angle, we have the three following congruences of segments:

.. math::

   \begin{aligned}
   (1)\quad \lambda b' &\equiv \lambda' c, \\
   (2)\quad \mu a' &\equiv \mu' c, \\
   (3)\quad \nu a' &\equiv \nu' b.
   \end{aligned}

But since, according to our hypothesis, :g:`l <0036.g1:l>` is parallel to :g:`l^* <0036.g1:l>` and :g:`m <0036.g1:m>` is parallel to :g:`m^* <0036.g1:m>`, the perpendiculars from :g:`O <0036.g1:O>` falling upon :g:`l^* <0036.g1:l>` and :g:`m^* <0036.g1:m>` must coincide with the perpendiculars from the same point falling upon :g:`l <0036.g1:l>` and :g:`m <0036.g1:m>`, and consequently, we have

.. math::

   \begin{aligned}
   (4)\quad \lambda c' &\equiv \lambda' b, \\
   (5)\quad \mu c' &\equiv \mu' a.
   \end{aligned}

Multiplying both members of congruence (3) by the symbol :math:`\lambda' \mu`, and remembering that, as we have already seen, the symbols in question are commutative, we have

.. math::

   \nu \lambda' \mu a' \equiv \nu' \mu \lambda' b.

In this congruence, we may replace :math:`\mu a'` in the first member by its value given in (2) and :math:`\lambda' b` in the second member by its value given in (4), thus obtaining as a result

.. math::

   \nu \lambda' \mu' c \equiv \nu' \mu \lambda c',

or

.. math::

   \nu \mu' \lambda' c \equiv \nu' \lambda \mu c'.

Here again in this congruence we can, by aid of (1), replace :math:`\lambda' c` by :math:`\lambda b'`, and, by aid of (5), we may replace in the second member :math:`\mu c'` by :math:`\mu' a`. We then have

.. math::

   \nu\mu'\lambda b' \equiv \nu'\lambda\mu' a,

or

.. math::

   \lambda\mu'\nu b' \equiv \lambda\mu'\nu' a.

Because of the significance of our symbols, we can conclude at once from this congruence that

.. math::

   \mu'\nu b' \equiv \mu'\nu' a,

and, consequently, that

.. math::

   (6)\quad \nu b' \equiv \nu' a.

If now we consider the perpendicular let fall from :g:`O <0036.g1:O>` upon :g:`n <0036.g1:n>` and draw perpendiculars to this same line from the points :g:`A <0034.g1:A>` and :g:`B' <0034.g1:B1>`, then congruence (6) shows that the feet of the last two perpendiculars must coincide; that is to say, the straight line :math:`n^{*} = AB'` makes a right angle with the perpendicular to :g:`n <0036.g1:n>` and, consequently, is parallel to :g:`n <0036.g1:n>`. This establishes the truth of Pascal's theorem.

Having given any straight line whatever, together with an arbitrary angle and a point lying outside of the given line, we can, by constructing the given angle and drawing a parallel line, find a straight line passing through the given point and cutting the given straight line at the given angle. By means of this construction, we can demonstrate Pascal's theorem in the following very simple manner, for which, however, I am indebted to another source.

.. picture:: 0037.g1.svg
   :alt: Fig. 20 — Alternate cyclic-quadrilateral proof of Pascal's theorem
   :caption: **Fig. 20.**

Through the point :g:`B <0037.g1:B>`, draw a straight line cutting :g:`OA' <0037.g1:[ O D1 ]>` in the point :g:`D' <0037.g1:D1>` and making with it the angle :g:`OCA' <0037.g1:< O C A1 )>`, so that the congruence

.. math::

   (1^*)\quad \angle OCA' \equiv \angle OD'B

is fulfilled. Now, according to a well known property of circles, :g:`CBD'A' <0037.g1:( A1 C B )>` is an inscribed quadrilateral, and, consequently, by aid of the theorem concerning the congruence of angles inscribed in the same segment of a circle, we have the congruence

.. math::

   (2^*)\quad \angle OBA' \equiv \angle OD'C.

Since, by hypothesis, :g:`CA' <0037.g1:/ C A1 />` and :g:`AC' <0037.g1:/ A C1 />` are parallel, we have

.. math::

   (3^*)\quad \angle OCA' \equiv \angle OAC',

and from :math:`(1^*)` and :math:`(3^*)` we obtain the congruence

.. math::

   \angle OD'B \equiv \angle OAC'.

However, :g:`BAD'C'` is also an inscribed quadrilateral, and, consequently, by virtue of the theorem relating to the angles of such a quadrilateral, we have the congruence

.. math::

   (4^*)\quad \angle OAD' \equiv \angle OC'B.

But as :g:`CB' <0037.g1:/ C B1 />` is, by hypothesis, parallel to :g:`BC' <0037.g1:/ B C1 />`, we have also

.. math::

   (5^*)\quad \angle OB'C \equiv \angle OC'B.

From :math:`(4^*)` and :math:`(5^*)`, we obtain the congruence

.. math::

   \angle OAD' \equiv \angle OB'C,

which shows that :g:`CAD'B'` is also an inscribed quadrilateral, and, hence, the congruence

.. math::

   (6^*)\quad \angle OAB' \equiv \angle OD'C,

is valid. From :math:`(2^*)` and :math:`(6^*)`, it follows that

.. math::

   \angle OBA' \equiv \angle OAB',

and this congruence shows that :g:`BA' <0037.g1:/ B A1 />` and :g:`AB' <0037.g1:/ A B1 />` are parallel as Pascal's theorem demands. In case :g:`D' <0037.g1:D1>` coincides with one of the points :g:`A' <0037.g1:A1>`, :g:`B' <0037.g1:B1>`, :g:`C' <0037.g1:C1>`, it is necessary to make a modification of this method, which evidently is not difficult to do.

.. [#fn1] :person:`F. Schur <schur>` has published in the :cite:`*Math. Ann.*, Vol. 51 <schur:1898>`, a very interesting proof of the theorem of :person:`Pascal <pascal>`, based upon the axioms I–II, IV.

.. toctree::
   :hidden:

   de
   summary
   notes
