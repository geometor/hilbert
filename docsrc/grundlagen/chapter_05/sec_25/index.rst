:layout: book
:canonical_id: § 25
:breadcrumb_title: § 25
:order: 25
:folios: 0063, 0064
:page: 57–58
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves the commutative law a + b = b + a and the associative law a + (b + c) = (a + b) + c for the congruence-free segment calculus by applying Desargues's theorem to parallel-sided triangle configurations.
:card_image: 0064.g1.svg
:media_style: vector

.. _grundlagen-en-s25:

§ 25. The Commutative and Associative Laws of Addition in the New Segment Calculus
==================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

We now investigate which of the laws of calculation set down in § 13 hold for our new :term:`segment calculus <streckenrechnung>` when we take as our foundation a planar geometry in which Axioms I 1–2, II–III are fulfilled and, in addition, :term:`Desargues's theorem <desarguesscher-satz>` holds.

Above all, we shall prove that for the addition of segments defined in § 24, the *commutative* law

.. math::

   a + b = b + a

holds. Let

.. math::

   \begin{aligned}
   a &= OA = OA', \\
   b &= OB = OB',
   \end{aligned}

where, in accordance with our stipulation, :g:`AA′ <0064.g1:/ A A1 />` and :g:`BB′ <0064.g1:/ B B1 />` are parallel to the unit line. Now we construct the points :g:`A″ <0064.g1:A2>` and :g:`B″ <0064.g1:B2>` by drawing :g:`A′A″ <0064.g1:/ A1 A2 />` as well as :g:`B′B″ <0064.g1:/ B1 B2 />` parallel to :g:`OA <0064.g1:[ O A ]>`, and further :g:`AB″ <0064.g1:/ A B2 />` and :g:`BA″ <0064.g1:/ B A2 />` parallel to :g:`OA′ <0064.g1:[ O A1 ]>`; as one immediately sees, our assertion then states that the joining line :g:`A″B″ <0064.g1:/ B2 A2 />` runs parallel to :g:`AA′ <0064.g1:/ A A1 />`. We recognize the truth of this assertion on the basis of Desargues's theorem (Theorem 32) as follows.

.. picture:: 0064.g1.svg
   :alt: Fig. 41 — Desarguesian proof of commutativity of addition a + b = b + a via perspective triangles AA′F, BB′D and OAA′, DB″A″ along dashed line OFD
   :caption: **Fig. 41.** :math:`a + b = b + a`. Proof of commutativity of addition: parallel triangles :g:`AA′F <0064.g1:< A A1 F >>` and :g:`BB′D <0064.g1:< B B1 D >>` force :g:`O, F, D <0064.g1:[ O D ]>` to be collinear, whence :g:`B″A″ <0064.g1:/ B2 A2 />` :math:`\parallel` :g:`AA′ <0064.g1:/ A A1 />`.

We denote the intersection point of :g:`AB″ <0064.g1:/ A B2 />` and :g:`A′A″ <0064.g1:/ A1 A2 />` by :g:`F <0064.g1:F>` and the intersection point of :g:`BA″ <0064.g1:/ B A2 />` and :g:`B′B″ <0064.g1:/ B1 B2 />` by :g:`D <0064.g1:D>`; then in the triangles :g:`AA′F <0064.g1:< A A1 F >>` and :g:`BB′D <0064.g1:< B B1 D >>` the corresponding sides are parallel to one another. By means of Desargues's theorem we conclude from this that the three points :g:`O <0064.g1:O>`, :g:`F <0064.g1:F>`, :g:`D <0064.g1:D>` lie on a :g:`straight line <0064.g1:[ O D ]>`. In consequence of this circumstance, the two triangles :g:`OAA′ <0064.g1:< O A A1 >>` and :g:`DB″A″ <0064.g1:< D B2 A2 >>` lie in such a way that the lines joining corresponding vertices pass through the same point :g:`F <0064.g1:F>`, and since in addition two pairs of corresponding sides—namely :g:`OA <0064.g1:/ O A />` and :g:`DB″ <0064.g1:/ B2 D />`, as well as :g:`OA′ <0064.g1:[ O A1 ]>` and :g:`DA″ <0064.g1:/ A2 D />`—are parallel to one another, by the second statement of Desargues's theorem (Theorem 32) the third sides :g:`AA′ <0064.g1:/ A A1 />` and :g:`B″A″ <0064.g1:/ B2 A2 />` also run parallel to one another.

For the proof of the *associative* law of addition

.. math::

   a + (b + c) = (a + b) + c

Figure 42 serves. Taking into account the commutative law of addition just proved, the above assertion expresses itself, as one sees, in the requirement that the straight line :g:`A″B″ <0064.g2:/ A2 B2 />` must run parallel to the unit line. The truth of this assertion is evident, since the :g:`hatched portion <0064.g2:T_hatch>` of Figure 42 coincides exactly with Figure 41.

.. picture:: 0064.g2.svg
   :alt: Fig. 42 — Proof of associativity of addition a + (b + c) = (a + b) + c with hatched upper sub-configuration identical to Fig. 41 showing A″B″ parallel to the unit line
   :caption: **Fig. 42.** :math:`a + (b + c) = (a + b) + c`. The :g:`hatched portion <0064.g2:T_hatch>` repeats Fig. 41, showing that :g:`A″B″ <0064.g2:/ A2 B2 />` runs parallel to the unit line.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
