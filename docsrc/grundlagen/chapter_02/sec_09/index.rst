:layout: book
:canonical_id: § 9
:breadcrumb_title: § 9
:order: 9
:folios: 0025, 0026, 0027
:page: 19–21
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Hilbert proves the relative consistency of Axiom Groups I–V by constructing a countable planar analytic model over the Pythagorean algebraic number field Omega closed under rational operations and square roots of 1 plus omega squared.
:card_image: 0027.g1.svg
:media_style: vector

.. _grundlagen-en-s9:

§ 9: Consistency of the Axioms
==============================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

The axioms of the five axiom groups set forth in Chapter I do not stand in contradiction with one another; that is, it is not possible by logical deductions to derive from them a fact that contradicts any one of the axioms laid down.\ [#fn_en_s9_1]_ To perceive this, it suffices to exhibit a geometry in which all axioms of the five groups are fulfilled.

Consider the domain :math:`\Omega` of all those algebraic numbers that arise when one starts from the number :math:`1` and applies a finite number of times the four arithmetic operations—addition, subtraction, multiplication, division—and the fifth operation :math:`\sqrt{1 + \omega^2}`, where :math:`\omega` may in each instance denote a number that has already arisen by means of those five operations.

We conceive of a pair of numbers :math:`(x, y)` of the domain :math:`\Omega` as a point, and the ratios of any three numbers :math:`(u : v : w)` from :math:`\Omega`, provided :math:`u, v` are not both zero, as a straight line; further, let the validity of the equation

.. math::

   ux + vy + w = 0

express that the point :math:`(x, y)` lies upon the straight line :math:`(u : v : w)`; thereby, as one easily sees, Axioms I 1–2 and III are fulfilled. The numbers of the domain :math:`\Omega` are all real; bearing in mind that they can be ordered according to their magnitude, we can easily make such conventions for our points and straight lines that all Axioms II of order are valid as well. Indeed, if :math:`(x_1, y_1), (x_2, y_2), (x_3, y_3), \dots` are any points upon a straight line, let this be their sequence on the straight line whenever the numbers :math:`x_1, x_2, x_3, \dots` or :math:`y_1, y_2, y_3, \dots` either steadily decrease or steadily increase in this sequence; furthermore, to fulfill the requirement of Axiom II 5, we need only stipulate that all points :math:`(x, y)` for which :math:`ux + vy + w` turns out smaller or greater than :math:`0` shall lie on the one side or the other side, respectively, of the straight line :math:`(u : v : w)`. One easily convinces oneself that this convention stands in agreement with the preceding convention, according to which the sequence of points on a straight line is already determined.

The laying off of segments and angles takes place by the familiar methods of analytic geometry. A transformation of the form

.. math::

   \begin{aligned}
   x' &= x + a, \\
   y' &= y + b
   \end{aligned}

effects the parallel translation of segments and angles. If, furthermore, the point :math:`(0, 0)` is denoted by :g:`O <0027.g1:O>`, the point :math:`(1, 0)` by :g:`E <0027.g1:E>`, and an arbitrary point :math:`(a, b)` by :g:`C <0027.g1:C>`, then by :g:`rotation <0027.g1:< P O P1 )>` through the angle :g:`∠COE <0027.g1:< C O E )>`, with :g:`O <0027.g1:O>` as the fixed center of rotation, the arbitrary point :g:`(x, y) <0027.g1:P>` yields the point :g:`(x', y') <0027.g1:P1>`, where

.. math::

   \begin{aligned}
   x' &= \frac{a}{\sqrt{a^2 + b^2}} x - \frac{b}{\sqrt{a^2 + b^2}} y, \\
   y' &= \frac{b}{\sqrt{a^2 + b^2}} x + \frac{a}{\sqrt{a^2 + b^2}} y
   \end{aligned}

is to be set.

.. picture:: 0027.g1.svg
   :alt: Fig. 14 — Coordinate axes with origin O(0, 0), unit point E(1, 0), point C(a, b), and rotation of (x, y) to (x', y') through angle COE in the Pythagorean field Omega.
   :caption: **Fig. 14.** Orthogonal rotation through angle COE in the countable Pythagorean model over Omega (§ 9).

Since the number

.. math::

   \sqrt{a^2 + b^2} = a\sqrt{1 + \left(\frac{b}{a}\right)^2}

again belongs to the domain :math:`\Omega`, the Congruence Axioms IV also hold under our conventions, and the Archimedean Axiom V is evidently fulfilled as well.

From this we conclude that every contradiction in the consequences of our axioms would also have to be discernible in the arithmetic of the domain :math:`\Omega`.

The corresponding mode of treatment for spatial geometry presents no difficulty.

If in the foregoing development we choose, instead of the domain :math:`\Omega`, the domain of all real numbers, we likewise obtain a geometry in which all Axioms I–V are valid. For our proof, the aid of the domain :math:`\Omega`, which contains only a countable set of elements, sufficed.

----

.. rubric:: Footnotes

.. [#fn_en_s9_1] Hilbert's relative :term:`consistency <widerspruchslosigkeit>` proof shows that Euclidean geometry—including :ref:`Euclid's Five Postulates <euclid:i.post>` and all of Axioms I–V—is consistent provided the arithmetic of the countable Pythagorean field :math:`\Omega` is consistent (examined epistemologically by :person:`Hoenen <hoenen>`, :cite:`*De Noetica Geometriae* <hoenen:1954>`).

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
