:layout: book
:canonical_id: § 7
:breadcrumb_title: § 7
:order: 7
:subtitle: Consequences of the Axioms of Congruence
:folios: 0018, 0019, 0020, 0021, 0022, 0023, 0024
:page: 12–18
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Congruence of triangles, supplementary and vertical angles, equality of right angles, and the angle sum of a triangle (Theorems 9–20).
:card_image: 0020.g1.svg
:media_style: vector

.. _grundlagen-en-s7:

§ 7
===

**Explanation.** Let the segment :g:`AB <0020.g1:/ A B />` be congruent to the segment :g:`A'B' <0020.g1:/ A1 B1 />`. Since by Axiom IV 1 the segment :g:`AB <0020.g1:/ A B />` is also congruent to :g:`AB <0020.g1:/ A B />`, it follows from Axiom IV 2 that :g:`A'B' <0020.g1:/ A1 B1 />` is congruent to :g:`AB <0020.g1:/ A B />`; we say that the two segments :g:`AB <0020.g1:/ A B />` and :g:`A'B' <0020.g1:/ A1 B1 />` are *congruent to one another*.

**Explanation.** If :math:`A, B, C, D, \dots, K, L` on :g:`a` and :math:`A', B', C', D', \dots, K', L'` on :g:`a'` are two rows of points such that all corresponding segments :g:`AB <0020.g1:/ A B />` and :g:`A'B' <0020.g1:/ A1 B1 />`, :g:`AC <0020.g1:/ A C />` and :g:`A'C' <0020.g1:/ A1 C1 />`, :g:`BC <0020.g1:/ B C />` and :g:`B'C' <0020.g1:/ B1 C1 />`, :math:`\dots`, :g:`KL` and :g:`K'L'` are respectively congruent to one another, then the two rows of points are said to be *congruent to one another*; :g:`A <0020.g1:A>` and :g:`A' <0020.g1:A1>`, :g:`B <0020.g1:B>` and :g:`B' <0020.g1:B1>`, :math:`\dots`, :g:`L` and :g:`L'` are called the *corresponding points* of the congruent point-rows.

From the linear axioms IV 1–3 we easily deduce the following theorems:

.. _grundlagen-en-thm-9:

**Theorem 9.** If the first of two congruent point-rows :math:`A, B, \dots, K, L` and :math:`A', B', \dots, K', L'` is ordered so that :g:`B <0020.g1:B>` lies between :g:`A <0020.g1:A>` on the one hand and :math:`C, D, \dots, K, L` on the other, :g:`C <0020.g1:C>` between :g:`A <0020.g1:A>`, :g:`B <0020.g1:B>` on the one hand and :math:`D, \dots, K, L` on the other, and so forth, then the points :math:`A', B', \dots, K', L'` are ordered in the same manner; that is, :g:`B' <0020.g1:B1>` lies between :g:`A' <0020.g1:A1>` on the one hand and :math:`C', D', \dots, K', L'` on the other, :g:`C' <0020.g1:C1>` lies between :g:`A' <0020.g1:A1>`, :g:`B' <0020.g1:B1>` on the one hand and :math:`D', \dots, K', L'` on the other, and so forth.

**Explanation.** Let angle :g:`(h, k) <0021.g1:h; 0021.g1:k>` be congruent to angle :g:`(h', k') <0021.g1:h1; 0021.g1:k1>`. Since by Axiom IV 4 angle :g:`(h, k) <0021.g1:h; 0021.g1:k>` is congruent to :g:`∠(h <0021.g1:h>`, :g:`k) <0021.g1:k>`, it follows from Axiom IV 5 that :g:`∠(h' <0021.g1:h1>`, :g:`k') <0021.g1:k1>` is congruent to :g:`∠(h <0021.g1:h>`, :g:`k) <0021.g1:k>`; we say that the two angles :g:`(h, k) <0021.g1:h; 0021.g1:k>` and :g:`(h', k') <0021.g1:h1; 0021.g1:k1>` are *congruent to one another*.

**Definition.** Two angles that have their vertex and one side in common, and whose non-common sides form a straight line, are called *supplementary angles* (*Nebenwinkel*). Two angles with a common vertex whose sides form straight lines are called *vertical angles* (*Scheitelwinkel*). An angle that is congruent to one of its supplementary angles is called a *right angle*.\ [#fn_en_s7_1]_

**Explanation.** Two triangles :g:`ABC <0020.g1:< A B C >>` and :g:`A'B'C' <0020.g1:< A1 B1 C1 >>` are called *congruent* to one another when all of the congruences

.. math::

   \begin{aligned}
   AB &\equiv A'B', & AC &\equiv A'C', & BC &\equiv B'C', \\
   \angle A &\equiv \angle A', & \angle B &\equiv \angle B', & \angle C &\equiv \angle C'
   \end{aligned}

are fulfilled.

.. _grundlagen-en-thm-10:

.. enunciation::

   **Theorem 10 (First Congruence Theorem for Triangles).**\ [#fn_en_s7_2]_ If for two triangles :g:`ABC <0020.g1:< A B C >>` and :g:`A'B'C' <0020.g1:< A1 B1 C1 >>` the congruences

   .. math::

      AB \equiv A'B', \quad AC \equiv A'C', \quad \angle A \equiv \angle A'

   hold, then the two triangles are congruent to one another. :just:`[Euclid I.4] <euclid:i.4>`

**Proof.** By Axiom IV 6 the congruences

.. math::

   \angle B \equiv \angle B' \quad \text{and} \quad \angle C \equiv \angle C'

are fulfilled, and thus it remains only to show that the sides :g:`BC <0020.g1:/ B C />` and :g:`B'C' <0020.g1:/ B1 C1 />` are congruent to one another.

.. picture:: 0020.g1.svg
   :alt: Fig. 9 — Triangles ABC and A'B'C' with auxiliary point D' on B'C' and dashed segment A'D' for the reductio proof of SAS congruence (Theorem 10).
   :caption: **Fig. 9.** Proof of the First Congruence Theorem for Triangles, SAS (Theorem 10).

.. assertion::
   :equal: 0020.g1:< B A C ) = 0020.g1:< B1 A1 D1 )

   Suppose now, on the contrary, that :g:`BC <0020.g1:/ B C />` were not :eq:`congruent <0020.g1:/ B C / = 0020.g1:/ B1 C1 />` to :g:`B'C' <0020.g1:/ B1 C1 />`, and determine on :g:`B'C' <0020.g1:/ B1 C1 />` the point :g:`D' <0020.g1:D1>` such that :g:`BC <0020.g1:/ B C />` :math:`\equiv` :g:`B'D' <0020.g1:/ B1 D1 />`; then the two triangles :g:`ABC <0020.g1:< A B C >>` and :g:`A'B'D' <0020.g1:< A1 B1 D1 >>` agree in two sides and the angle included between them; by Axiom IV 6 the two angles :g:`∠BAC <0020.g1:< B A C )>` and :g:`∠B'A'D' <0020.g1:< B1 A1 D1 )>` are therefore in particular :eq:`congruent <0020.g1:< B A C ) = 0020.g1:< B1 A1 D1 )>` to one another. By Axiom IV 5 the two angles :g:`∠B'A'C' <0020.g1:< B1 A1 C1 )>` and :g:`∠B'A'D' <0020.g1:< B1 A1 D1 )>` would consequently also have to turn out congruent to one another; this is impossible, since by Axiom IV 4 every angle can be laid off upon a given half-ray toward a given side in a plane in only one way. Thereby the proof of Theorem 10 is completely established.

Just as easily we prove the further fact:

.. _grundlagen-en-thm-11:

.. enunciation::

   **Theorem 11 (Second Congruence Theorem for Triangles).**\ [#fn_en_s7_3]_ If in two triangles one side and the two adjacent angles are respectively congruent, then the triangles are always congruent. :just:`[Euclid I.26] <euclid:i.26>`

We are now in a position to prove the following important facts:

.. _grundlagen-en-thm-12:

.. enunciation::

   **Theorem 12.** If two angles :g:`∠ABC <0020.g2:< A B C )>` and :g:`∠A'B'C' <0020.g2:< A1 B1 C1 )>` are :eq:`congruent <0020.g2:< A B C ) = 0020.g2:< A1 B1 C1 )>` to one another, then their supplementary angles :g:`∠CBD <0020.g2:< C B D )>` and :g:`∠C'B'D' <0020.g2:< C1 B1 D1 )>` are also :eq:`congruent <0020.g2:< C B D ) = 0020.g2:< C1 B1 D1 )>` to one another.\ [#fn_en_s7_4]_ :just:`[Euclid I.13] <euclid:i.13>`

.. picture:: 0020.g2.svg
   :alt: Fig. 10 — Congruent angles ABC and A'B'C' with collinear bases ABD and A'B'D' and supplementary angles CBD and C'B'D' (Theorem 12).
   :caption: **Fig. 10.** Congruence of supplementary angles of congruent angles (Theorem 12).

**Proof.** We choose the points :g:`A' <0020.g2:A1>`, :g:`C' <0020.g2:C1>`, :g:`D' <0020.g2:D1>` on the sides passing through :g:`B' <0020.g2:B1>` in such a way that

.. math::

   A'B' \equiv AB, \quad C'B' \equiv CB, \quad D'B' \equiv DB.

In the two triangles :g:`ABC <0020.g2:< A B C >>` and :g:`A'B'C' <0020.g2:< A1 B1 C1 >>` the sides :g:`AB <0020.g2:/ A B />` and :g:`CB <0020.g2:/ B C />` are then respectively congruent to the sides :g:`A'B' <0020.g2:/ A1 B1 />` and :g:`C'B' <0020.g2:/ B1 C1 />`, and since moreover the angles :g:`∠ABC <0020.g2:< A B C )>` and :g:`∠A'B'C' <0020.g2:< A1 B1 C1 )>` included by these sides are congruent to one another by hypothesis, it follows by Theorem 10 that these triangles are congruent; that is, the congruences

.. math::

   AC \equiv A'C' \quad \text{and} \quad \angle BAC \equiv \angle B'A'C'

hold. Since, on the other hand, by Axiom IV 3 the segments :g:`AD <0020.g2:/ A D />` and :g:`A'D' <0020.g2:/ A1 D1 />` are congruent to one another, it follows once more from Theorem 10 that the triangles :g:`CAD <0022.g1:< C A D )>` and :g:`C'A'D' <0022.g1:< C1 A1 D1 )>` are congruent; that is, the congruences

.. math::

   CD \equiv C'D' \quad \text{and} \quad \angle ADC \equiv \angle A'D'C'

hold; and from this, by considering the triangles :g:`BCD <0020.g2:< C B D >>` and :g:`B'C'D' <0020.g2:< C1 B1 D1 >>`, there follows by Axiom IV 6 the congruence of the angles :g:`∠CBD <0020.g2:< C B D )>` and :g:`∠C'B'D' <0020.g2:< C1 B1 D1 )>`.

An immediate consequence of Theorem 12 is the theorem on the congruence of vertical angles.\ [#fn_en_s7_5]_

.. _grundlagen-en-thm-13:

.. enunciation::

   **Theorem 13.** Let the angle :g:`(h, k) <0021.g1:< A O B )>` in the plane :g:`α` be congruent to the angle :g:`(h', k') <0021.g1:< A1 O1 B1 )>` in the plane :g:`α'`, and furthermore let :g:`l <0021.g1:l>` be a half-ray of the plane :g:`α` emanating from the vertex :g:`O <0021.g1:O>` of angle :g:`(h, k) <0021.g1:< A O B )>` and running in the interior of this angle: then there always exists a half-ray :g:`l' <0021.g1:l1>` in the plane :g:`α'` emanating from the vertex :g:`O' <0021.g1:O1>` of angle :g:`(h', k') <0021.g1:< A1 O1 B1 )>` and running in the interior of this angle :g:`(h', k') <0021.g1:< A1 O1 B1 )>` such that

   .. math::

      \angle(h, l) \equiv \angle(h', l') \quad \text{and} \quad \angle(k, l) \equiv \angle(k', l').

.. picture:: 0021.g1.svg
   :alt: Fig. 11 — Congruent angles (h, k) at O and (h', k') at O' with transversals AB, A'B' and corresponding interior rays l, l' meeting them at C, C' (Theorem 13).
   :caption: **Fig. 11.** Transfer of an interior ray between congruent angles (Theorem 13).

**Proof.** We denote the vertices of the angles :g:`(h, k) <0021.g1:< A O B )>` and :g:`(h', k') <0021.g1:< A1 O1 B1 )>` by :g:`O <0021.g1:O>`, :g:`O' <0021.g1:O1>` respectively, and then determine on the sides :g:`h <0021.g1:h>`, :g:`k <0021.g1:k>`, :g:`h' <0021.g1:h1>`, :g:`k' <0021.g1:k1>` the points :g:`A <0021.g1:A>`, :g:`B <0021.g1:B>`, :g:`A' <0021.g1:A1>`, :g:`B' <0021.g1:B1>` in such a way that the congruences

.. math::

   OA \equiv O'A' \quad \text{and} \quad OB \equiv O'B'

are fulfilled. Because of the congruence of the triangles :g:`OAB <0021.g1:< O A B >>` and :g:`O'A'B' <0021.g1:< O1 A1 B1 >>`, we obtain

.. math::

   AB \equiv A'B', \quad \angle OAB \equiv \angle O'A'B', \quad \angle OBA \equiv \angle O'B'A'.

Let the straight line :g:`AB <0021.g1:/ A B />` intersect :g:`l <0021.g1:l>` at :g:`C <0021.g1:C>`; if we then determine on the segment :g:`A'B' <0021.g1:/ A1 B1 />` the point :g:`C' <0021.g1:C1>` such that :g:`A'C' <0021.g1:/ A1 C1 />` :math:`\equiv` :g:`AC <0021.g1:/ A C />`, then :g:`O'C' <0021.g1:/ O1 C1 />` is the sought half-ray :g:`l' <0021.g1:l1>`. Indeed, from :g:`AC <0021.g1:/ A C />` :math:`\equiv` :g:`A'C' <0021.g1:/ A1 C1 />` and :g:`AB <0021.g1:/ A B />` :math:`\equiv` :g:`A'B' <0021.g1:/ A1 B1 />` the congruence :g:`BC <0021.g1:/ B C />` :math:`\equiv` :g:`B'C' <0021.g1:/ B1 C1 />` can easily be inferred by means of Axiom IV 3; now the triangles :g:`OAC` and :g:`O'A'C'`, as well as the triangles :g:`OBC` and :g:`O'B'C'`, prove to be congruent to one another; from this follow the assertions of Theorem 13.

In a similar manner we arrive at the following fact:

.. _grundlagen-en-thm-14:

**Theorem 14.** Let :g:`h <0021.g1:h>`, :g:`k <0021.g1:k>`, :g:`l <0021.g1:l>` on the one hand and :g:`h' <0021.g1:h1>`, :g:`k' <0021.g1:k1>`, :g:`l' <0021.g1:l1>` on the other be each three half-rays emanating from one point and lying in one plane: if the congruences

.. math::

   \angle(h, l) \equiv \angle(h', l') \quad \text{and} \quad \angle(k, l) \equiv \angle(k', l')

are fulfilled, then we always also have

.. math::

   \angle(h, k) \equiv \angle(h', k').

On the basis of Theorems 12 and 13 we succeed in proving the following simple theorem, which :person:`Euclid <euclid>`—wrongly, in my opinion—placed among the :ref:`axioms <euclid:i.post.4>`:

.. _grundlagen-en-thm-15:

.. enunciation::

   **Theorem 15.** All right angles are congruent to one another.\ [#fn_en_s7_6]_ :just:`[Euclid I.Post.4] <euclid:i.post.4>`

.. picture:: 0022.g1.svg
   :alt: Fig. 12 — Two pairs of supplementary right angles BAD/CAD and B'A'D'/C'A'D' with auxiliary dashed rays AD'' and AD''' for the proof of Theorem 15.
   :caption: **Fig. 12.** Proof that all right angles are congruent (Theorem 15, proving Euclid's Fourth Postulate).

**Proof.** Let the angle :g:`BAD <0022.g1:< B A D )>` be congruent to its supplementary angle :g:`CAD <0022.g1:< C A D )>`, and likewise let the angle :g:`B'A'D' <0022.g1:< B1 A1 D1 )>` be congruent to its supplementary angle :g:`C'A'D' <0022.g1:< C1 A1 D1 )>`; then :g:`∠BAD <0022.g1:< B A D )>`, :g:`∠CAD <0022.g1:< C A D )>`, :g:`∠B'A'D' <0022.g1:< B1 A1 D1 )>`, :g:`∠C'A'D' <0022.g1:< C1 A1 D1 )>` are all right angles. Suppose, contrary to our assertion, that the right angle :g:`B'A'D' <0022.g1:< B1 A1 D1 )>` were not congruent to the right angle :g:`BAD <0022.g1:< B A D )>`, and lay off :g:`∠B'A'D' <0022.g1:< B1 A1 D1 )>` upon the half-ray :g:`AB <0022.g1:/ A B />` so that the resulting side :g:`AD'' <0022.g1:/ A D2 />` falls either into the interior of angle :g:`BAD <0022.g1:< B A D )>` or into the interior of angle :g:`CAD <0022.g1:< C A D )>`; suppose, say, the former possibility occurs. On account of the congruence of the angles :g:`B'A'D' <0022.g1:< B1 A1 D1 )>` and :g:`BAD'' <0022.g1:< B A D2 )>`, it follows by Theorem 12 that the angle :g:`C'A'D' <0022.g1:< C1 A1 D1 )>` is also congruent to the angle :g:`CAD''`, and since the angles :g:`B'A'D' <0022.g1:< B1 A1 D1 )>` and :g:`C'A'D' <0022.g1:< C1 A1 D1 )>` are by hypothesis congruent to one another, Axiom IV 5 shows that the angle :g:`BAD'' <0022.g1:< B A D2 )>` must also be congruent to the angle :g:`CAD''`. Since furthermore :g:`∠BAD <0022.g1:< B A D )>` is congruent to :g:`∠CAD <0022.g1:< C A D )>`, we can by Theorem 13 find within the angle :g:`CAD <0022.g1:< C A D )>` a half-ray :g:`AD''' <0022.g1:/ A D3 />` emanating from :g:`A <0022.g1:A>` such that :g:`∠BAD'' <0022.g1:< B A D2 )>` is congruent to :g:`∠CAD''' <0022.g1:< C A D3 )>` and at the same time :g:`∠DAD''` is congruent to :g:`∠DAD'''`. Now, however, :g:`∠BAD'' <0022.g1:< B A D2 )>` was congruent to :g:`∠CAD''`, and thus by Axiom IV 5 :g:`∠CAD''` would also have to be congruent to :g:`∠CAD''' <0022.g1:< C A D3 )>`; this is impossible, because by Axiom IV 4 every angle can be laid off upon a given half-ray toward a given side in a plane in only one way. Herewith the proof of Theorem 15 is established.

We can now introduce the terms “*acute angle*” and “*obtuse angle*” in the familiar manner.\ [#fn_en_s7_7]_

The theorem on the congruence of the base angles :g:`∠A <0020.g1:A>` and :g:`∠B <0020.g1:B>` in an isosceles triangle :g:`ABC <0020.g1:< A B C >>`\ [#fn_en_s7_8]_ follows immediately by applying Axiom IV 6 to triangle :g:`ABC <0020.g1:< A B C >>` and triangle :g:`BAC <0020.g1:< B A C )>`. With the aid of this theorem and by invoking Theorem 14, we then easily prove in the familiar way the following fact:

.. _grundlagen-en-thm-16:

.. enunciation::

   **Theorem 16 (Third Congruence Theorem for Triangles).**\ [#fn_en_s7_9]_ If in two triangles the three sides are respectively congruent, then the triangles are congruent. :just:`[Euclid I.8] <euclid:i.8>`

**Explanation.** Any finite number of points is called a *figure*; if all points of the figure lie in one plane, it is called a *plane figure*.

Two figures are called *congruent* if their points can be paired with one another in such a way that all segments and angles thereby paired with one another are congruent.

As one recognizes from Theorems 9 and 12, congruent figures have the following properties: three points of a straight line also lie on a straight line in every congruent figure. The ordering of points in corresponding planes with respect to corresponding straight lines is the same in congruent figures; the same holds of the sequence of corresponding points on corresponding straight lines.

The most general theorem of congruence for the plane and for space is expressed as follows:

.. _grundlagen-en-thm-17:

**Theorem 17.** If :math:`(A, B, C, \dots)` and :math:`(A', B', C', \dots)` are congruent plane figures and :g:`P` denotes a point in the plane of the first, then in the plane of the second figure there can always be found a point :g:`P'` such that :math:`(A, B, C, \dots, P)` and :math:`(A', B', C', \dots, P')` are again congruent figures. If the two figures contain at least three points not lying on one straight line, then the construction of :g:`P'` is possible in only one way.

.. _grundlagen-en-thm-18:

**Theorem 18.** If :math:`(A, B, C, \dots)` and :math:`(A', B', C', \dots)` are congruent figures and :g:`P` denotes an arbitrary point, then there can always be found a point :g:`P'` such that the figures :math:`(A, B, C, \dots, P)` and :math:`(A', B', C', \dots, P')` are congruent. If the figure :math:`(A, B, C, \dots)` contains at least four points not lying in one plane, then the construction of :g:`P'` is possible in only one way.

This theorem contains the important result that all *spatial* facts of congruence—that is, of motion in space—are (when Axiom Groups I and II are adjoined) purely consequences of the six *linear* and *plane* axioms of congruence set forth above; thus the Axiom of Parallels is *not necessary* for establishing them.

If we adjoin the Axiom of Parallels III to the axioms of congruence, we easily arrive at the familiar facts:

.. _grundlagen-en-thm-19:

.. enunciation::

   **Theorem 19.** If two parallels are cut by a third straight line, then the corresponding angles and alternate angles are congruent; and conversely, the congruence of corresponding or alternate angles entails that the straight lines are parallel.\ [#fn_en_s7_10]_ :just:`[Euclid I.27, Euclid I.29] <euclid:i.27, euclid:i.29>`

.. _grundlagen-en-thm-20:

.. enunciation::

   **Theorem 20.** The angles of a triangle together make up two right angles.\ [#fn_en_s7_11]_ :just:`[Euclid I.32] <euclid:i.32>`

**Definition.** If :g:`M` is an arbitrary point in a plane :g:`α`, then the totality of all points :g:`A <0020.g1:A>` for which the segments :g:`MA` are congruent to one another is called a *circle*; :g:`M` is called the *center of the circle*.\ [#fn_en_s7_12]_

On the basis of this definition there follow easily, with the help of Axiom Groups III–IV, the familiar theorems concerning the circle—in particular, the possibility of constructing a circle through any three points not lying on one straight line, as well as the theorem on the congruence of all inscribed angles over the same chord, and the theorem concerning the angles of a cyclic quadrilateral.\ [#fn_en_s7_13]_

----

.. rubric:: Footnotes

.. [#fn_en_s7_1] Compare :ref:`Euclid I.Def.10 <euclid:i.def.10>` (definition of a right angle).
.. [#fn_en_s7_2] Compare :ref:`Euclid I.4 <euclid:i.4>` (SAS triangle congruence), where :person:`Euclid <euclid>` appealed to superposition (:ref:`Common Notion 4 <euclid:i.cn.4>`).
.. [#fn_en_s7_3] Compare :ref:`Euclid I.26 <euclid:i.26>` (ASA triangle congruence).
.. [#fn_en_s7_4] Compare :ref:`Euclid I.13 <euclid:i.13>` (adjacent angles on a straight line equal two right angles).
.. [#fn_en_s7_5] Compare :ref:`Euclid I.15 <euclid:i.15>` (vertical angles are equal).
.. [#fn_en_s7_6] Proves :ref:`Euclid's Fourth Postulate <euclid:i.post.4>` (“that all right angles are equal to one another”) strictly from Axioms I, II, and IV.
.. [#fn_en_s7_7] Compare :ref:`Euclid I.Def.11 <euclid:i.def.11>` (obtuse angle) and :ref:`I.Def.12 <euclid:i.def.12>` (acute angle).
.. [#fn_en_s7_8] Compare :ref:`Euclid I.5 <euclid:i.5>` (*pons asinorum*). Note that Hilbert writes *gleichschenkligen Dreiecke* (isosceles triangle), whereas Townsend's 1902 English text inadvertently rendered this as “equilateral triangle.”
.. [#fn_en_s7_9] Compare :ref:`Euclid I.8 <euclid:i.8>` (SSS triangle congruence).
.. [#fn_en_s7_10] Compare :ref:`Euclid I.27 <euclid:i.27>`, :ref:`I.28 <euclid:i.28>`, and :ref:`I.29 <euclid:i.29>`.
.. [#fn_en_s7_11] Compare :ref:`Euclid I.32 <euclid:i.32>` (the three interior angles of a triangle are equal to two right angles).
.. [#fn_en_s7_12] Compare :ref:`Euclid I.Def.15 <euclid:i.def.15>` (definition of circle and center).
.. [#fn_en_s7_13] Compare :ref:`Euclid IV.5 <euclid:iv.5>` (circumscribing a circle about a triangle), :ref:`Euclid III.21 <euclid:iii.21>` (angles in the same segment of a circle are equal), and :ref:`Euclid III.22 <euclid:iii.22>` (opposite angles of a cyclic quadrilateral equal two right angles).

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
