:layout: book
:type: translation
:language: en
:canonical_id: § 11 (Townsend 1902)
:breadcrumb_title: § 11 (1902)
:order: 11
:folios: 0029, 0030
:page: 23–24
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s11:

§ 11: Independence of the Axioms of Congruence
==============================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

We shall show the independence of the axioms of congruence by demonstrating that axiom IV, 6, or what amounts to the same thing, that the first theorem of congruence for triangles (theorem 10) cannot be deduced from the remaining axioms I, II, III, IV 1–5, V by any logical process of reasoning.

Select, as the points, straight lines, and planes of our new geometry of space, the points, straight lines, and planes of ordinary geometry, and define the laying off of an angle as in ordinary geometry, for example, as explained in § 9. We will, however, define the laying off of segments in another manner. Let :g:`A_1`, :g:`A_2` be two points which, in ordinary geometry, have the co-ordinates :math:`x_1`, :math:`y_1`, :math:`z_1` and :math:`x_2`, :math:`y_2`, :math:`z_2`, respectively. We will now define the length of the segment :math:`A_1 A_2` as the positive value of the expression

.. math::

   \sqrt{(x_1-x_2+y_1-y_2)^2 + (y_1-y_2)^2 + (z_1-z_2)^2}

and call the two segments :g:`A_1A_2` and :math:`A'_1A'_2` congruent when they have equal lengths in the sense just defined.

It is at once evident that, in the geometry of space thus defined, the axioms I, II, III, IV 1–2, 4–5, V are all fulfilled.

In order to show that axiom IV, 3 also holds, we select an arbitrary straight line :math:`a` and upon it three points :g:`A_1`, :g:`A_2`, :g:`A_3` so that :g:`A_2` shall lie between :g:`A_1` and :g:`A_3`. Let the points :math:`x`, :math:`y`, :math:`z` of the straight line :math:`a` be given by means of the equations

.. math::

   \begin{aligned}
   x &= \lambda t + \lambda', \\
   y &= \mu t + \mu', \\
   z &= \nu t + \nu',
   \end{aligned}

where :math:`\lambda`, :math:`\lambda'`, :math:`\mu`, :math:`\mu'`, :math:`\nu`, :math:`\nu'` represent certain constants and :math:`T` is a parameter. If :math:`t_1`, :math:`t_2\ (<t_1)`, :math:`t_3\ (<t_2)` are the values of the parameter corresponding to the points :g:`A_1`, :g:`A_2`, :g:`A_3` we have as the lengths of the three segments :g:`A_1A_2` :g:`A_2A_3` and :g:`A_1A_3` respectively, the following values:

.. math::

   (t_1-t_2) \left| \sqrt{(\lambda + \mu)^2 + \mu^2 + \nu^2} \right|

.. math::

   (t_2-t_3) \left| \sqrt{(\lambda + \mu)^2 + \mu^2 + \nu^2} \right|

.. math::

   (t_1-t_3) \left| \sqrt{(\lambda + \mu)^2 + \mu^2 + \nu^2} \right|

Consequently, the length of :g:`A_1A_3` is equal to the sum of the lengths of the segments :g:`A_1A_2` and :g:`A_2A_3`. But this result is equivalent to the existence of axiom IV, 3.

Axiom IV, 6, or rather the first theorem of congruence for triangles, is not always fulfilled in this geometry. Consider, for example, in the plane :math:`z = 0`, the four points

| :g:`O <0030.g1:O>`, having the co-ordinates :math:`x = 0`, :math:`y = 0`
| :g:`A <0030.g1:A>`, having the co-ordinates :math:`x = 1`, :math:`y = 0`
| :g:`B <0030.g1:B>`, having the co-ordinates :math:`x = 0`, :math:`y = 1`
| :g:`C <0030.g1:C>`, having the co-ordinates :math:`x = \frac{1}{2}`, :math:`y = \frac{1}{2}`

.. picture:: 0030.g1.svg
   :alt: Fig. 15 — Right isosceles counterexample triangle OAB with midpoint C(1/2, 1/2) in the plane z = 0
   :caption: **Fig. 15.**

Then, in the right triangles :g:`OAC <0030.g1:< O A C >>` and :g:`OBC <0030.g1:< O B C >>`, the angles at :g:`C <0030.g1:C>` as also the adjacent sides :g:`AC <0030.g1:/ A C />` and :g:`BC <0030.g1:/ B C />` are respectively congruent; for, the side :g:`OC <0030.g1:/ O C />` is common to the two triangles and the sides :g:`AC <0030.g1:/ A C />` and :g:`BC <0030.g1:/ B C />` have the same length, namely, :math:`\frac{1}{2}`. However, the third sides :g:`OA <0030.g1:/ O A />` and :g:`OB <0030.g1:/ O B />` have the lengths :math:`1` and :math:`\sqrt{2}`, respectively, and are not, therefore, congruent.

It is not difficult to find in this geometry two triangles for which axiom IV, 6, itself is not valid.

.. toctree::
   :hidden:

   de
   summary
   notes
