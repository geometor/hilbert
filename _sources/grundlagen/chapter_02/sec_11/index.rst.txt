:layout: book
:canonical_id: § 11
:breadcrumb_title: § 11
:order: 11
:folios: 0029, 0030
:page: 23–24
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Establishes the independence of Congruence Axiom IV 6 (the SAS triangle congruence theorem) by replacing Euclidean length with an anisotropic coordinate norm while preserving ordinary angles and linear segment addition.
:card_image: 0030.g1.svg
:media_style: vector

.. _grundlagen-en-s11:

§ 11: Independence of the Axioms of Congruence
==============================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

We shall recognize the :term:`independence <unabhaengigkeit>` of the :term:`axioms of congruence <congruenz>` by carrying out the proof that Axiom IV 6—or, what comes to the same thing, the first congruence theorem for triangles, namely Theorem 10—cannot be derived by logical inference from the remaining axioms I, II, III, IV 1–5, and V.

We select the points, straight lines, and planes of ordinary geometry also as the elements of the new spatial geometry, and we define the laying off of angles likewise as in ordinary geometry—for instance, in the manner set forth in § 9; by contrast, we define the laying off of :term:`segments <strecke>` in a different way. Let two points :math:`A_1, A_2` have in ordinary geometry the coordinates :math:`x_1, y_1, z_1` and :math:`x_2, y_2, z_2`, respectively; we then designate the positive value of

.. math::

   \sqrt{(x_1 - x_2 + y_1 - y_2)^2 + (y_1 - y_2)^2 + (z_1 - z_2)^2}

as the *length* of the segment :math:`A_1 A_2`, and we now call any two segments :math:`A_1 A_2` and :math:`A'_1 A'_2` congruent to each other if they have equal lengths in the sense just stipulated.

It is immediately evident that in the spatial geometry thus constructed the axioms I, II, III, IV 1–2, 4–5, and V are valid.

To show that Axiom IV 3 is also fulfilled, we choose an arbitrary straight line :math:`a` and upon it three points :math:`A_1, A_2, A_3` such that :math:`A_2` lies :term:`between <zwischen>` :math:`A_1` and :math:`A_3`. Let the points :math:`(x, y, z)` of the straight line :math:`a` be given by the equations

.. math::

   \begin{aligned}
   x &= \lambda t + \lambda', \\
   y &= \mu t + \mu', \\
   z &= \nu t + \nu',
   \end{aligned}

in which :math:`\lambda, \lambda', \mu, \mu', \nu, \nu'` denote certain constants and :math:`t` a parameter. If :math:`t_1`, :math:`t_2 \; (< t_1)`, and :math:`t_3 \; (< t_2)` are the parameter values corresponding to the points :math:`A_1, A_2, A_3`, then we find for the lengths of the three segments :math:`A_1 A_2`, :math:`A_2 A_3`, and :math:`A_1 A_3`, respectively, the expressions

.. math::

   \begin{aligned}
   &(t_1 - t_2)\left|\sqrt{(\lambda + \mu)^2 + \mu^2 + \nu^2}\right|, \\
   &(t_2 - t_3)\left|\sqrt{(\lambda + \mu)^2 + \mu^2 + \nu^2}\right|, \\
   &(t_1 - t_3)\left|\sqrt{(\lambda + \mu)^2 + \mu^2 + \nu^2}\right|,
   \end{aligned}

and consequently the sum of the lengths of the segments :math:`A_1 A_2` and :math:`A_2 A_3` is equal to the length of the segment :math:`A_1 A_3`; this circumstance ensures the validity of Axiom IV 3.

Axiom IV 6, or rather the first congruence theorem for triangles, is not always fulfilled in our geometry. For if we consider in the plane :math:`z = 0` the four points

| :g:`O <0030.g1:O>` with the coordinates :math:`x = 0, \quad y = 0`,
| :g:`A <0030.g1:A>` with the coordinates :math:`x = 1, \quad y = 0`,
| :g:`B <0030.g1:B>` with the coordinates :math:`x = 0, \quad y = 1`,
| :g:`C <0030.g1:C>` with the coordinates :math:`x = \frac{1}{2}, \quad y = \frac{1}{2}`,

.. picture:: 0030.g1.svg
   :alt: Fig. 15 — Right isosceles counterexample triangle OAB with midpoint C(1/2, 1/2) on hypotenuse AB, where OA has length 1 and OB has length √2 under the anisotropic norm
   :caption: **Fig. 15.** Counterexample triangles :g:`OAC <0030.g1:< O A C >>` and :g:`OBC <0030.g1:< O B C >>` in the plane :math:`z = 0` demonstrating the independence of Axiom IV 6.

then in the two (right-angled) triangles :g:`OAC <0030.g1:< O A C >>` and :g:`OBC <0030.g1:< O B C >>`, the angles at :g:`C <0030.g1:C>` (:g:`∠OCA <0030.g1:< O C A )>` and :g:`∠OCB <0030.g1:< O C B )>`) and the adjacent sides are correspondingly congruent, since the side :g:`OC <0030.g1:/ O C />` is common to both triangles and the segments :g:`AC <0030.g1:/ A C />` and :g:`BC <0030.g1:/ B C />` possess the same length :math:`\frac{1}{2}`. On the other hand, the third sides :g:`OA <0030.g1:/ O A />` and :g:`OB <0030.g1:/ O B />` have the lengths :math:`1` and :math:`\sqrt{2}`, respectively, and are therefore not congruent to each other.

It is also not difficult to find in this geometry two triangles for which Axiom IV 6 itself is not fulfilled.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
