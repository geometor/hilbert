:layout: book
:canonical_id: § 19
:breadcrumb_title: § 19
:order: 19
:folios: 0047, 0048, 0049
:page: 41–43
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves parallelograms and triangles of equal base and altitude are of equal content (Theorems 25-27), exhibits a non-Archimedean pair that is of equal content yet not equidecomposable, and states Theorem 28 analyzing Euclid I.39 and Common Notion 5.
:card_image: 0048.g1.svg
:media_style: vector

.. _grundlagen-en-s19:

§ 19: Parallelograms and Triangles with Equal Base and Altitude
===============================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

The well-known :ref:`line of reasoning of Euclid <euclid:i.35>` illustrated in the accompanying figures yields the theorem:

.. picture:: 0048.g1.svg
   :alt: Fig. 29 — Two-panel Euclidean diagram showing overlapping (left) and far-sheared (right) pairs of parallelograms on a common base and between the same parallels
   :caption: **Fig. 29.** Pairs of parallelograms on a common base (:g:`overlapping pair <0048.g1:P1>` and :g:`sheared parallelogram <0048.g1:P2>` at left; :g:`far-sheared pair <0048.g1:P3>` and :g:`second parallelogram <0048.g1:P4>` at right) with pairwise congruent end triangles (:g:`left triangle <0048.g1:T1>`, :g:`congruent counterpart <0048.g1:T2>`; :g:`right triangle <0048.g1:T3>`, :g:`congruent counterpart <0048.g1:T4>`) illustrating Theorem 25.

.. _grundlagen-en-thm-25:

**Theorem 25.** *Two* :g:`parallelograms <0048.g1:P1>` *with equal* :g:`base <0048.g1:/ A B />` *and equal altitude are* :term:`of equal content <inhaltsgleich>` *with each other.*

Furthermore, the well-known fact holds:

.. picture:: 0048.g2.svg
   :alt: Fig. 30 — Midline dissection of triangle ABC via midpoints D of AC and E of BC extended to F, forming parallelogram ABFD with congruent triangles DEC and FBE
   :caption: **Fig. 30.** Midline dissection proving Theorem 26: :g:`triangle ABC <0048.g2:< A B C >>` and :g:`parallelogram ABFD <0048.g2:< A B F D >>` share trapezoid :math:`ABED` and congruent triangles :g:`DEC <0048.g2:< D E C >>` and :g:`FBE <0048.g2:< F B E >>`.

.. _grundlagen-en-thm-26:

**Theorem 26.** *Every triangle* :g:`ABC <0048.g2:< A B C >>` *is always* :term:`equidecomposable <flaechengleich>` *with a certain parallelogram having equal* :g:`base <0048.g2:/ A B />` *and half the altitude.*

**Proof.** If one bisects :g:`AC <0048.g2:/ A C />` at :g:`D <0048.g2:D>` and :g:`BC <0048.g2:/ B C />` at :g:`E <0048.g2:E>` and then extends :g:`DE <0048.g2:/ D E />` by its own length :g:`EF <0048.g2:/ E F />` to :g:`F <0048.g2:F>`, the triangles :g:`DEC <0048.g2:< D E C >>` and :g:`FBE <0048.g2:< F B E >>` are congruent to each other, and consequently triangle :g:`ABC <0048.g2:< A B C >>` and parallelogram :g:`ABFD <0048.g2:< A B F D >>` are equidecomposable (and hence of equal content).

From Theorem 25 and Theorem 26, by invoking Theorem 24, there follows immediately:

.. _grundlagen-en-thm-27:

**Theorem 27.** *Two triangles with equal base and equal altitude are* :term:`of equal content <inhaltsgleich>` *with each other.*

As is well known, one customarily shows that two triangles with equal base and equal altitude are also always :term:`equidecomposable <flaechengleich>`. We observe, however, that *this proof is not possible without making use of the* :term:`Axiom of Archimedes <archimedisches-axiom>`; in fact, in our :term:`non-Archimedean geometry <nicht-archimedische-geometrie>` (cf. Chapter II, § 12) one can without difficulty specify two such triangles that possess equal base and equal altitude—and are consequently of equal content in accordance with Theorem 27—yet are nevertheless *not* equidecomposable. As an example, let two triangles :math:`ABC` and :math:`ABD` serve, with common base :math:`AB = 1` and equal altitude :math:`1`, when the vertex :math:`C` of the first triangle lies perpendicularly above :math:`A`, and in the second triangle the foot :math:`F` of the altitude dropped from the vertex :math:`D` is so situated that :math:`AF = t`.

The remaining theorems of elementary geometry concerning equal content of polygons—in particular the :ref:`Pythagorean theorem <euclid:i.47>`—are easy consequences of the theorems just established. Nevertheless, in the further execution of the theory of areas we encounter an essential difficulty. In particular, our considerations thus far leave open whether all polygons might not always be of equal content with one another. In that case, all the theorems established above would be vacuous and devoid of significance. Furthermore, the more general question arises whether two rectangles of equal content sharing a common side must also necessarily agree in their other side—that is, whether a rectangle is uniquely determined by one side and its area.

As closer reflection shows, in order to answer the questions raised we require the converse of Theorem 27, which reads as follows:

.. _grundlagen-en-thm-28:

**Theorem 28.** *If two triangles of equal content have equal bases, then they also have equal altitudes.*

This fundamental Theorem 28 is found in the :ref:`first book of the Elements of Euclid as the 39th proposition <euclid:i.39>`; in its proof, however, :person:`Euclid <euclid>` appeals to the general proposition of magnitudes: :ref:`“Καὶ τὸ ὅλον τοῦ μέρους μεῖζόν ἐστιν” <euclid:i.cn.5>` (“And the whole is greater than the part”)—a procedure that amounts to the introduction of a new geometric axiom concerning areas.

We now succeed in establishing Theorem 28, and therewith the theory of areas, along the path projected here—that is, solely with the aid of the planar axioms without using the :term:`Axiom of Archimedes <archimedisches-axiom>`. To see this, we require the concept of the :term:`measure of area <flaechenmass>`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
