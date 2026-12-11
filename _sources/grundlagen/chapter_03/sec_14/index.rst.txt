:layout: book
:canonical_id: § 14
:breadcrumb_title: § 14
:order: 14
:subtitle: Proof of Pascal's Theorem
:folios: 0034, 0035, 0036, 0037, 0038
:page: 28–32
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Two-line affine Pascal's theorem (Theorem 21) derived directly from planar incidence, order, parallels, and congruence without Archimedes's axiom.
:card_image: 0034.g1.svg
:media_style: vector

.. _grundlagen-en-s14:

§ 14
====

In this and the following chapter we take as the foundation of our investigation the planar axioms of all groups with the exception of the :term:`Axiom of Archimedes <archimedisches-axiom>`, that is, the axioms I 1–2 and II–IV. In the present Chapter III we propose to establish :person:`Euclid <euclid>`\ ’s :ref:`theory of proportion <euclid:book-v>` by means of the axioms just named—that is, *in the plane and independently of the Axiom of Archimedes*.

For this purpose we first prove a fact that is a special case of the well-known theorem of :person:`Pascal <pascal>` from the theory of conic sections, and which I shall hereafter designate briefly as :term:`Pascal's Theorem <pascalscher-satz>`. This theorem reads:

.. picture:: 0034.g1.svg
   :alt: Fig. 16 — Affine Pascal configuration on two intersecting lines bearing points C, B, A and A′, B′, C′ with parallel pairs CB′ ∥ BC′, CA′ ∥ AC′, and BA′ ∥ AB′
   :caption: **Fig. 16.** Affine configuration of :term:`Pascal's Theorem <pascalscher-satz>` (Theorem 21) on two intersecting lines :g:`AC <0034.g1:[ A C ]>` and :g:`A′C′ <0034.g1:[ A1 C1 ]>`.

.. _grundlagen-en-thm-21:

.. enunciation::

   **Theorem 21** [#fn_en_s14_1]_ **(Pascal's Theorem).** *Let* :g:`A <0034.g1:A>`, :g:`B <0034.g1:B>`, :g:`C <0034.g1:C>` *and* :g:`A′ <0034.g1:A1>`, :g:`B′ <0034.g1:B1>`, :g:`C′ <0034.g1:C1>` *be, respectively, three points on each of two intersecting straight lines, all distinct from the point of intersection of the lines; if then* :g:`CB′ <0034.g1:/ C B1 />` *is parallel to* :g:`BC′ <0034.g1:/ B C1 />` *and* :g:`CA′ <0034.g1:/ C A1 />` *is parallel to* :g:`AC′ <0034.g1:/ A C1 />`, *then* :g:`BA′ <0034.g1:/ B A1 />` *is also parallel to* :g:`AB′ <0034.g1:/ A B1 />`.

In order to carry out the proof of this theorem, we first introduce the following notation. In a right-angled triangle (:g:`Fig. 17 <0035.g1:< A B C >>`), the leg :g:`a <0035.g1:a>` is evidently uniquely determined by the hypotenuse :g:`c <0035.g1:c>` and the base angle :g:`α <0035.g1:alpha>` included by :g:`a <0035.g1:a>` and :g:`c <0035.g1:c>`; we write briefly

.. math::

   a = \alpha c,

so that the symbol :g:`αc <0035.g1:c>` always denotes a definite :term:`segment <strecke>` whenever :g:`c <0035.g1:c>` is an arbitrarily given segment and :g:`α <0035.g1:alpha>` is an arbitrarily given acute angle.

.. picture:: 0035.g1.svg
   :alt: Fig. 17 — Right-angled triangle defining the projection operator a = αc from hypotenuse c and acute base angle α
   :caption: **Fig. 17.** Right-angled triangle defining the segment-angle operator :math:`a = \alpha c`.

Now let :g:`c <0035.g1:c>` denote an arbitrary segment and let :g:`α <0035.g1:alpha>`, :g:`β <0035.g2:< B A D )>` denote any two acute angles; we assert that the segment congruence

.. math::

   \alpha\beta c \equiv \beta\alpha c

always holds, and hence that the symbols :g:`α <0035.g1:alpha>`, :g:`β <0035.g2:< B A D )>` are always interchangeable with each other.

To prove this assertion, we take the segment :g:`c = <0035.g1:c>` :g:`AB <0035.g2:/ A B />` and lay off at :g:`A <0035.g2:A>` to both sides of this segment the angles :g:`α <0035.g2:< B A C )>` and :g:`β <0035.g2:< B A D )>`. Then from :g:`B <0035.g2:B>` we drop the perpendiculars :g:`BC <0035.g2:/ B C />` and :g:`BD <0035.g2:/ B D />` onto the other sides of these angles, join :g:`C <0035.g2:C>` with :g:`D <0035.g2:D>`, and finally drop from :g:`A <0035.g2:A>` the perpendicular :g:`AE <0035.g2:/ A E />` onto :g:`CD <0035.g2:/ C D />`.

.. picture:: 0035.g2.svg
   :alt: Fig. 18 — Cyclic-quadrilateral right-triangle construction with hypotenuse AB = c, perpendiculars BC and BD, chord CD, and altitude AE proving αβc ≡ βαc
   :caption: **Fig. 18.** Construction proving the commutativity of right-triangle projection operators :math:`\alpha\beta c \equiv \beta\alpha c`.

Since the angles :g:`∠ACB <0035.g2:< A C B )>` and :g:`∠ADB <0035.g2:< A D B )>` are right angles, the four points :g:`A <0035.g2:A>`, :g:`B <0035.g2:B>`, :g:`C <0035.g2:C>`, :g:`D <0035.g2:D>` lie upon a circle, and accordingly the two angles :g:`∠ACD <0035.g2:< A C D )>` and :g:`∠ABD <0035.g2:< A B D )>` are congruent to each other as inscribed angles on the same chord :g:`AD <0035.g2:/ A D />`. Now, on the one hand :g:`∠ACD <0035.g2:< A C D )>` together with :g:`∠CAE <0035.g2:< C A E )>`, and on the other hand :g:`∠ABD <0035.g2:< A B D )>` together with :g:`∠BAD <0035.g2:< B A D )>`, each make a right angle; consequently the angles :g:`∠CAE <0035.g2:< C A E )>` and :g:`∠BAD <0035.g2:< B A D )>` are also congruent to each other, that is,

.. math::

   \angle CAE \equiv \beta,

and therefore

.. math::

   \angle DAE \equiv \alpha.

We now obtain immediately the segment congruences

.. math::

   \begin{aligned}
   \beta c &\equiv AD, & \alpha c &\equiv AC, \\
   \alpha\beta c &\equiv \alpha(AD) \equiv AE, & \beta\alpha c &\equiv \beta(AC) \equiv AE,
   \end{aligned}

and from this follows the correctness of the congruence asserted above.

We now return to the figure of :term:`Pascal's Theorem <pascalscher-satz>` and denote the point of intersection of the two straight lines by :g:`O <0036.g1:O>`, and the segments :g:`OA <0036.g1:[ O a ]>`, :g:`OB`, :g:`OC`, :g:`OA' <0036.g1:[ O c1 ]>`, :g:`OB'`, :g:`OC'`, :g:`CB' <0034.g1:/ C B1 />`, :g:`BC' <0034.g1:/ B C1 />`, :g:`CA' <0034.g1:/ C A1 />`, :g:`AC' <0034.g1:/ A C1 />`, :g:`BA' <0034.g1:/ B A1 />`, :g:`AB' <0034.g1:/ A B1 />` by :g:`a <0036.g1:a>`, :g:`b <0036.g1:b>`, :g:`c <0036.g1:c>`, :g:`a′ <0036.g1:a1>`, :g:`b′ <0036.g1:b1>`, :g:`c′ <0036.g1:c1>`, :g:`l <0036.g1:l>`, :g:`l* <0036.g1:lstar>`, :g:`m <0036.g1:m>`, :g:`m* <0036.g1:mstar>`, :g:`n <0036.g1:n>`, :g:`n* <0036.g1:nstar>`, respectively.

.. picture:: 0036.g1.svg
   :alt: Fig. 19 — Labeled Pascal configuration with intersection point O, segments c, b, a and a′, b′, c′, and parallel pairs l ∥ l*, m ∥ m*, n ∥ n*
   :caption: **Fig. 19.** Labeled Pascal configuration from vertex :g:`O <0036.g1:O>` along rays :g:`OA <0036.g1:[ O a ]>` and :g:`OA′ <0036.g1:[ O c1 ]>`.

Next we drop perpendiculars from :g:`O <0036.g1:O>` onto :g:`l <0036.g1:l>`, :g:`m <0036.g1:m>`, :g:`n <0036.g1:n>`; let the perpendicular to :g:`l <0036.g1:l>` include with the two straight lines :g:`OA <0036.g1:[ O a ]>` and :g:`OA′ <0036.g1:[ O c1 ]>` the acute angles :math:`\lambda', \lambda`, and let the perpendiculars to :g:`m <0036.g1:m>` and :g:`n <0036.g1:n>` form with the straight lines :g:`OA <0036.g1:[ O a ]>` and :g:`OA′ <0036.g1:[ O c1 ]>` the acute angles :math:`\mu', \mu` and :math:`\nu', \nu`, respectively. Expressing these three perpendiculars in two ways in the manner indicated above, by means of the hypotenuses and base angles in the respective right-angled triangles, we obtain the following three segment congruences:

.. math::

   \begin{aligned}
   (1)\quad \lambda b' &\equiv \lambda' c, \\
   (2)\quad \mu a' &\equiv \mu' c, \\
   (3)\quad \nu a' &\equiv \nu' b.
   \end{aligned}

Since by hypothesis :g:`l <0036.g1:l>` is parallel to :g:`l* <0036.g1:lstar>` and :g:`m <0036.g1:m>` is parallel to :g:`m* <0036.g1:mstar>`, the perpendiculars to be dropped from :g:`O <0036.g1:O>` onto :g:`l* <0036.g1:lstar>` and :g:`m* <0036.g1:mstar>` coincide with the perpendiculars onto :g:`l <0036.g1:l>` and :g:`m <0036.g1:m>`, respectively, and we thus obtain

.. math::

   \begin{aligned}
   (4)\quad \lambda c' &\equiv \lambda' b, \\
   (5)\quad \mu c' &\equiv \mu' a.
   \end{aligned}

Applying the symbol :math:`\lambda'\mu` on the left and right to congruence (3), and bearing in mind that by what was proved above the symbols in question are interchangeable with one another, we find

.. math::

   \nu\lambda'\mu a' \equiv \nu'\mu\lambda' b.

In this congruence we take account of congruence (2) on the left and congruence (4) on the right; then there results

.. math::

   \nu\lambda'\mu' c \equiv \nu'\mu\lambda c'

or

.. math::

   \nu\mu'\lambda' c \equiv \nu'\lambda\mu c'.

In this we take account of congruence (1) on the left and congruence (5) on the right; then there results

.. math::

   \nu\mu'\lambda b' \equiv \nu'\lambda\mu' a

or

.. math::

   \lambda\mu'\nu b' \equiv \lambda\mu'\nu' a.

Because of the meaning of our symbols, we immediately infer from the last congruence that

.. math::

   \mu'\nu b' \equiv \mu'\nu' a

and from this

.. math::

   (6)\quad \nu b' \equiv \nu' a.

If we now fix our attention upon the perpendicular dropped from :g:`O <0036.g1:O>` onto :g:`n <0036.g1:n>`, and drop perpendiculars onto it from :g:`a <0036.g1:a>` (:g:`A <0034.g1:A>`) and :g:`b′ <0036.g1:b1>` (:g:`B' <0034.g1:B1>`), congruence (6) shows that the feet of the latter two perpendiculars coincide—that is, the straight line :g:`n* <0036.g1:nstar>` (:g:`= AB' <0034.g1:/ A B1 />`) stands perpendicular to the perpendicular onto :g:`n <0036.g1:n>` and is therefore parallel to :g:`n <0036.g1:n>`. With this the proof of :term:`Pascal's Theorem <pascalscher-satz>` is completed.

When any straight line, a point outside it, and any angle are given, one can evidently, by laying off this angle and drawing a parallel, find a straight line that passes through the given point and intersects the given straight line under the given angle. In view of this circumstance, we may also avail ourselves for the proof of Pascal's Theorem of the following simple line of reasoning, which I owe to a communication from another quarter.

.. picture:: 0037.g1.svg
   :alt: Fig. 20 — Cyclic-quadrilateral proof of Pascal's Theorem showing rays OA and OD′, circumcircle through A′, C, B, D′, auxiliary chords D′C, D′B, D′A, and three equal-angle families
   :caption: **Fig. 20.** Alternate cyclic-quadrilateral proof of Pascal's Theorem via auxiliary point :g:`D′ <0037.g1:D1>` and circumcircle :g:`CBD′A′ <0037.g1:( A1 C B )>`.

Through the point :g:`B <0037.g1:B>` draw a straight line that meets :g:`OA′ <0037.g1:[ O D1 ]>` at the point :g:`D′ <0037.g1:D1>` under the angle :g:`∠OCA′ <0037.g1:< O C A1 )>`, so that the congruence

.. math::

   (1^*)\quad \angle OCA' \equiv \angle OD'B

holds; then, by a well-known theorem from the theory of the circle, :g:`CBD′A′ <0037.g1:( A1 C B )>` is a cyclic quadrilateral, and consequently by the theorem on the congruence of inscribed angles subtending the same chord, the congruence

.. math::

   (2^*)\quad \angle OBA' \equiv \angle OD'C

holds. Since by hypothesis :g:`CA′ <0037.g1:/ C A1 />` and :g:`AC′ <0037.g1:/ A C1 />` are parallel to each other, we have

.. math::

   (3^*)\quad \angle OCA' \equiv \angle OAC';

from :math:`(1^*)` and :math:`(3^*)` we infer the congruence

.. math::

   \angle OD'B \equiv \angle OAC';

but then :g:`BAD'C'` is also a cyclic quadrilateral, and hence by the theorem on the angles in a cyclic quadrilateral the congruence

.. math::

   (4^*)\quad \angle OAD' \equiv \angle OC'B

holds. Since furthermore by hypothesis :g:`CB′ <0037.g1:/ C B1 />` is parallel to :g:`BC′ <0037.g1:/ B C1 />`, we also have

.. math::

   (5^*)\quad \angle OB'C \equiv \angle OC'B;

from :math:`(4^*)` and :math:`(5^*)` we infer the congruence

.. math::

   \angle OAD' \equiv \angle OB'C;

this finally shows that :g:`CAD'B'` is a cyclic quadrilateral, and hence the congruence

.. math::

   (6^*)\quad \angle OAB' \equiv \angle OD'C

also holds. From :math:`(2^*)` and :math:`(6^*)` it follows that

.. math::

   \angle OBA' \equiv \angle OAB',

and this congruence shows that :g:`BA′ <0037.g1:/ B A1 />` and :g:`AB′ <0037.g1:/ A B1 />` are parallel to each other, as Pascal's Theorem requires.

Should :g:`D′ <0037.g1:D1>` coincide with one of the points :g:`A′ <0037.g1:A1>`, :g:`B′ <0037.g1:B1>`, :g:`C′ <0037.g1:C1>`, a modification of this line of reasoning becomes necessary, which is easily seen.

----

.. rubric:: Footnotes

.. [#fn_en_s14_1] :person:`F. Schur <schur>` has published an interesting proof of Pascal's Theorem on the basis of all the axioms I–II and IV in the :cite:`*Math. Ann.*, Vol. 51 <schur:1898>`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
