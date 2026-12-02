:layout: book
:canonical_id: § 21
:breadcrumb_title: § 21
:order: 21
:folios: 0052, 0053, 0054, 0055
:page: 46–49
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves the converse equivalence between equal polygonal content and equal segment-valued area measure (Theorem 30) and deduces De Zolt's theorem (Theorem 31) independently of the Archimedean axiom.
:card_image: 0052.g1.svg
:media_style: vector

.. _grundlagen-en-s21:

§ 21. Equal Content and the Measure of Area
===========================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

In § 20 we found that polygons of :term:`equal content <inhaltsgleich>` always have the same :term:`measure of area <flaechenmass>`. This statement can also be inverted.

.. picture:: 0052.g1.svg
   :alt: Fig. 34 — Two right-angled triangles ABC and AB′C′ sharing a common right angle at A, with parallel connecting lines BC′ and B′C
   :caption: **Fig. 34.** Right-angled triangles :g:`ABC <0052.g1:< A B C >>` and :g:`AB′C′ <0052.g1:< A B1 C1 >>` sharing a right angle at :g:`A <0052.g1:A>`, with :g:`BC′ <0052.g1:/ B C1 />` parallel to :g:`B′C <0052.g1:/ C B1 />`.

To prove this converse, we first consider two triangles :g:`ABC <0052.g1:< A B C >>` and :g:`AB′C′ <0052.g1:< A B1 C1 >>` with a common right angle at :g:`A <0052.g1:A>`. The measures of area of these two triangles are expressed by the formulas

.. math::

   F(ABC) = \frac{1}{2} AB \cdot AC, \quad F(AB'C') = \frac{1}{2} AB' \cdot AC'.

If we assume that these two measures of area are equal to one another, it follows that

.. math::

   AB \cdot AC = AB' \cdot AC' \quad \text{or} \quad AB : AB' = AC' : AC,

and from this it follows by Theorem 23 that the two straight lines :g:`BC′ <0052.g1:/ B C1 />` and :g:`B′C <0052.g1:/ C B1 />` are parallel to one another; thereupon, by Theorem 27, the two triangles :g:`BC′B′ <0052.g1:< B C1 B1 >>` and :g:`BC′C <0052.g1:< B C1 C >>` prove to be of equal content. By adjoining the triangle :g:`ABC′ <0052.g1:< A B C1 >>`, it follows that the two triangles :g:`ABC <0052.g1:< A B C >>` and :g:`AB′C′ <0052.g1:< A B1 C1 >>` are of equal content. We have thereby recognized that two right-angled triangles having the same measure of area are always of equal content.

If we now take an arbitrary triangle with base :math:`g` and altitude :math:`h`, it is by Theorem 27 of equal content with a right-angled triangle having the two legs :math:`g` and :math:`h`; and since the original triangle evidently possesses the same measure of area as the right-angled triangle, it follows that the restriction to right-angled triangles in the foregoing consideration was unnecessary. We have thus recognized *that any two arbitrary triangles having the same measure of area are always of equal content*.

Now let an arbitrary polygon :math:`P` with measure of area :math:`g` be given; let :math:`P` be decomposed into :math:`n` triangles having measures of area :math:`g_1, g_2, \dots, g_n`, respectively; then

.. math::

   g = g_1 + g_2 + \dots + g_n.

.. picture:: 0053.g1.svg
   :alt: Fig. 35 — Triangle ABC with base AB = g subdivided at A₁, A₂, A₃, …, A_{n−1} into segments g₁, g₂, g₃, …, g_n and altitude h = 1
   :caption: **Fig. 35.** Triangle :g:`ABC <0053.g1:< A B C >>` with base :g:`AB <0053.g1:/ A B />` :math:`= g`, altitude :g:`h <0053.g1:/ C H />` :math:`= 1`, and sub-triangles :g:`AA_1C <0053.g1:< A A1 C >>`, :g:`A_1A_2C <0053.g1:< A1 A2 C >>`, …, :g:`A_{n-1}BC <0053.g1:< An1 B C >>`.

We now construct a triangle :g:`ABC <0053.g1:< A B C >>` with base :g:`AB <0053.g1:/ A B />` :math:`= g` and altitude :g:`h <0053.g1:/ C H />` :math:`= 1`, and mark upon the base the points :g:`A_1 <0053.g1:A1>`, :g:`A_2 <0053.g1:A2>`, …, :g:`A_{n-1} <0053.g1:An1>` so that

.. math::

   g_1 = AA_1, \quad g_2 = A_1A_2, \;\dots,\; g_{n-1} = A_{n-2}A_{n-1}, \quad g_n = A_{n-1}B.

Since the triangles within the polygon :math:`P` possess respectively the same measures of area as the triangles :g:`AA_1C <0053.g1:< A A1 C >>`, :g:`A_1A_2C <0053.g1:< A1 A2 C >>`, …, :math:`A_{n-2}A_{n-1}C`, :g:`A_{n-1}BC <0053.g1:< An1 B C >>`, by what was just proved they are also of equal content with them; consequently the polygon :math:`P` is of equal content with a triangle having base :math:`g` and altitude :math:`h = 1`. From this it follows by means of Theorem 24 that two polygons having the same measure of area are always of equal content.

We combine the two facts established in this section and the preceding one into the following theorem:

.. _grundlagen-en-thm-30:

**Theorem 30.** *Two polygons of equal content always have the same measure of area*; and conversely: *Two polygons having the same measure of area are always of equal content.*

In particular, two rectangles of equal content having a common side must also agree in their remaining sides. There also follows the theorem:

.. _grundlagen-en-thm-31:

**Theorem 31.** If a rectangle is decomposed by straight lines into several triangles and even a single one of these triangles is omitted, one can no longer fill out the rectangle with the remaining triangles.

This Theorem 31 was proved by :person:`F. Schur <schur>` [#fn_en_s21_1]_ and :person:`W. Killing <killing>` [#fn_en_s21_2]_ with the aid of the :term:`Archimedean axiom <archimedisches-axiom>`, and was set down as an axiom by :person:`O. Stolz <stolz>` [#fn_en_s21_3]_. In the foregoing it has been shown that it holds wholly independently of the Archimedean axiom. Theorem 31, moreover, does not by itself suffice to establish :ref:`Euclid's theorem on the equality of altitudes in triangles of equal content on the same base <euclid:i.39>` (Theorem 28) if one abstains from applying the Archimedean axiom.

In proving Theorems 28, 29, and 30 we have made essential use of the :term:`segment calculus <streckenrechnung>` introduced in Chapter III, § 15, and since this rests essentially upon :term:`Pascal's theorem <pascalscher-satz>` (Theorem 21), Pascal's theorem reveals itself as the most important cornerstone for the theory of plane areas. We readily recognize that, conversely, Pascal's theorem can also be recovered from Theorems 27 and 28.

Of two polygons :math:`P` and :math:`Q`, we call :math:`P` *smaller in content* or *larger in content* than :math:`Q`, respectively, according as the measure of area :math:`F(P)` turns out to be smaller or larger than :math:`F(Q)`. From the foregoing it is clear that the concepts *of equal content*, *smaller in content*, and *larger in content* are mutually exclusive. We further recognize easily that a polygon lying wholly in the interior of another polygon must always be smaller in content than the latter.

With this we have established the essential theorems of the theory of plane areas.

----

.. rubric:: Footnotes

.. [#fn_en_s21_1] *Sitzungsberichte der Dorpater Naturf. Ges.* 1892.

.. [#fn_en_s21_2] :cite:`Grundlagen der Geometrie <killing:1893>`, Vol. 2, Sec. 5, § 5, 1898.

.. [#fn_en_s21_3] :cite:`Monatshefte für Math. und Phys. <stolz:1894>`, Vol. 5, 1894.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
