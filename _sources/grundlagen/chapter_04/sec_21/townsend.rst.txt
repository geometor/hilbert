:layout: book
:type: translation
:language: en
:canonical_id: § 21 (Townsend 1902)
:breadcrumb_title: § 21 (1902)
:order: 21
:folios: 0052, 0053, 0054, 0055
:page: 46–49
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s21:

§ 21: Equality of Content and the Measure of Area
=================================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

In § 20 we have found that polygons having equal content have also equal measures of area. The converse of this is also true.

.. picture:: 0052.g1.svg
   :alt: Fig. 34 — Two right-angled triangles ABC and AB′C′ sharing a right angle at A with BC′ parallel to B′C
   :caption: **Fig. 34.**

In order to prove the converse, let us consider two triangles :g:`ABC <0052.g1:< A B C >>` and :g:`AB'C' <0052.g1:< A B1 C1 >>` having a common right angle at :g:`A <0052.g1:A>`. The measures of area of these two triangles are expressed by the formulæ

.. math::

   \begin{aligned}
   F(ABC) &= \frac{1}{2}AB \cdot AC, \\
   F(AB'C') &= \frac{1}{2}AB' \cdot AC'.
   \end{aligned}

We now assume that these measures of area are equal to each other, and consequently we have

.. math::

   AB \cdot AC = AB' \cdot AC',

or

.. math::

   AB:AB' = AC':AC.

From this proposition, it follows, according to theorem 23, that the two straight lines :g:`BC' <0052.g1:/ B C1 />` and :g:`B'C <0052.g1:/ C B1 />` are parallel, and hence, by theorem 27, the two triangles :g:`BC'B' <0052.g1:< B C1 B1 >>` and :g:`BC'C <0052.g1:< B C1 C >>` are of equal content. By the addition of the triangle :g:`ABC' <0052.g1:< A B C1 >>`, it follows that the two triangles :g:`ABC <0052.g1:< A B C >>` and :g:`AB'C' <0052.g1:< A B1 C1 >>` are of equal content. We have then shown that two right triangles having the same measure of area are always of equal content.

Take now any arbitrary triangle having the base :g:`g` and the altitude :g:`h <0053.g1:/ C H />`. Then, according to theorem 27, it has equal content with a right triangle having the two sides :g:`g` and :g:`h <0053.g1:/ C H />`. Since the original triangle had evidently the same measure of area as the right triangle, it follows that, in the above consideration, the restriction to right triangles was not necessary. Hence, two *arbitrary triangles with equal measures of area are also of equal content*.

Moreover, let us suppose :g:`P` to be any polygon having the measure of area :g:`g` and let :g:`P` be decomposed into :math:`n` triangles having respectively the measures of area :math:`g_1`, :math:`g_2`, :math:`g_3`, :math:`\ldots`, :math:`g_n`. Then, we have

.. math::

   g = g_1 + g_2 + g_3 + \cdots + g_n.

.. picture:: 0053.g1.svg
   :alt: Fig. 35 — Triangle ABC with base AB = g subdivided into segments g₁, g₂, …, g_n and altitude h = 1
   :caption: **Fig. 35.**

Construct now a triangle :g:`ABC <0053.g1:< A B C >>` having the base :math:`AB=g` and the altitude :math:`h = 1`. Take, upon the base of this triangle, the points :g:`A_1 <0053.g1:A1>`, :g:`A_2 <0053.g1:A2>`, :math:`\ldots`, :g:`A_{n-1} <0053.g1:An1>` so that :math:`g_1=AA_1`, :math:`g_1=A_1A_2`, :math:`\ldots`, :math:`g_{n-1}=A_{n-2}A_{n-1}`, :math:`g_n=A_{n-1}B`.

Since the triangles composing the polygon :g:`P` have respectively the same measures of area as the triangles :g:`AA_1C <0053.g1:< A A1 C >>`, :g:`A_1A_2C <0053.g1:< A1 A2 C >>`, :math:`\ldots`, :math:`A_{n-2}A_{n-1}C`, :math:`A_{n-1}BC`, it follows from what has already been demonstrated that they have also the same content as these triangles. Consequently, the polygon :g:`P` and a triangle, having the base :g:`g` and the altitude :math:`h = 1` are of equal content. From this, it follows, by the application of theorem 24, that two polygons having equal measures of area are always of equal content.

We can now combine the proposition of this section with that demonstrated in the last, and thus obtain the following theorem:

.. _grundlagen-townsend-thm-30:

**Theorem 30.** Two polygons of equal content have always equal measures of area. Conversely, two polygons having equal measures of area are always of equal content.

In particular, if two rectangles are of equal content and have one side in common, then their remaining sides are respectively congruent. Hence, we have the following proposition:

.. _grundlagen-townsend-thm-31:

**Theorem 31.** If we decompose a rectangle into several triangles by means of straight lines and then omit one of these triangles, we can no longer make up completely the rectangle from the triangles which remain.

This theorem has been demonstrated by :person:`F. Schur <schur>` [#fn1]_ and by :person:`W. Killing <killing>`, [#fn2]_ but by making use of the axiom of :person:`Archimedes <archimedes>`. By :person:`O. Stolz <stolz>`, [#fn3]_ it has been regarded as an axiom. In the foregoing discussion, it has been shown that it is completely independent of the axiom of Archimedes. However, when we disregard the axiom of Archimedes, this theorem (31) is not sufficient of itself to enable us to demonstrate :ref:`Euclid's theorem concerning the equality of altitudes of triangles having equal content and equal bases <euclid:i.40>`. (Theorem 28.)

In the demonstration of theorems 28, 29, and 30, we have employed essentially the algebra of segments introduced in § 15, p. 46, and as this depends substantially upon Pascal's theorem (theorem 21), we see that this theorem is really the corner-stone in the theory of areas. We may, by the aid of theorems 27 and 28, easily establish the converse of Pascal's theorem.

Of two polygons :g:`P` and :g:`Q`, we call :g:`P` the smaller or larger in content according as the measure of area

:math:`F(P)` is less or greater than the measure of area :math:`F(Q)`. From what has already been said, it is clear that the notions, equal content, smaller content, larger content, are mutually exclusive. Moreover, we easily see that a polygon, which lies wholly within another polygon, must always be of smaller content than the exterior one.

With this we have established the important theorems in the theory of areas.

----

.. rubric:: Footnotes

.. [#fn1] :cite:`*Sitzungsberichte der Dorpater Naturf. Ges.* 1892 <schur:1892>`.

.. [#fn2] :cite:`*Grundlagen der Geometrie*, Vol. 2, Chapter 5, § 5, 1898 <killing:1893>`.

.. [#fn3] :cite:`*Monatshefte für Math. und Phys.* 1894 <stolz:1894>`.

.. toctree::
   :hidden:

   de
   summary
   notes
