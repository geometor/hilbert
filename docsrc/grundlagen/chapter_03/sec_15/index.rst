:layout: book
:canonical_id: § 15
:breadcrumb_title: § 15
:order: 15
:folios: 0038, 0039, 0040, 0041
:page: 32–35
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Constructs a purely geometric calculus of segments (Streckenrechnung) using collinear addition and parallel-line multiplication, proving the commutative, associative, and distributive laws directly from Pascal's Theorem and congruence.
:card_image: 0039.g1.svg
:media_style: vector

.. _grundlagen-en-s15:

§ 15: The Calculus of Segments Based upon Pascal's Theorem
==========================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

:term:`Pascal's Theorem <pascalscher-satz>`, proved in the preceding section, puts us in a position to introduce into geometry a :term:`calculus of segments <streckenrechnung>` in which all the rules of calculation for real numbers remain valid without alteration.

Instead of the word “congruent” and the sign :math:`\equiv`, we make use in the calculus of segments of the word “equal” and the sign :math:`=`.

If :math:`A, B, C` are three points of a straight line and :math:`B` lies :term:`between <zwischen>` :math:`A` and :math:`C`, then we designate :g:`c <0039.g1:c>` (:math:`= AC`) as the *sum* of the two :term:`segments <strecke>` :g:`a <0039.g1:a>` (:math:`= AB`) and :g:`b <0039.g1:b>` (:math:`= BC`) and set

.. math::

   c = a + b.

.. picture:: 0039.g1.svg
   :alt: Unnumbered figure — Collinear segment addition c = a + b
   :caption: Collinear segment addition :g:`a <0039.g1:a>` + :g:`b <0039.g1:b>` = :g:`c <0039.g1:c>`.

The segments :g:`a <0039.g1:a>` and :g:`b <0039.g1:b>` are called *smaller* than :g:`c <0039.g1:c>`, in symbols:

.. math::

   a < c, \quad b < c,

and :g:`c <0039.g1:c>` is called *greater* than :g:`a <0039.g1:a>` and :g:`b <0039.g1:b>`, in symbols:

.. math::

   c > a, \quad c > b.

From the linear :term:`axioms of congruence <congruenz>` IV 1–3 we easily gather that for the addition of segments just defined, the *associative* law

.. math::

   a + (b + c) = (a + b) + c

as well as the *commutative* law

.. math::

   a + b = b + a

is valid.

In order to define geometrically the product of a segment :g:`a <0039.g2:a>` by a segment :g:`b <0039.g2:b>`, we employ the following construction. We first choose an arbitrary segment, which remains the same throughout the entire discussion, and denote it by :g:`1 <0039.g2:1>`. Next, upon the one side :g:`Ob <0039.g2:[ O b ]>` of a :g:`right angle <0039.g2:< b O ab )>` from the vertex :g:`O <0039.g2:O>`, we lay off the segment :g:`1 <0039.g2:1>` and also from the vertex :g:`O <0039.g2:O>` the segment :g:`b <0039.g2:b>`; then upon the other side :g:`O(ab) <0039.g2:[ O ab ]>` we lay off the segment :g:`a <0039.g2:a>`. We join the endpoints of the segments :g:`1 <0039.g2:1>` and :g:`a <0039.g2:a>` by a :g:`straight line <0039.g2:/ 1 a />` and draw a :g:`parallel <0039.g2:/ b ab />` to this straight line through the endpoint of the segment :g:`b <0039.g2:b>`; let this parallel cut off upon the other side a segment :math:`c` (:g:`ab <0039.g2:ab>`): we then call this segment :math:`c` the *product* of the segment :math:`a` by the segment :math:`b` and denote it by

.. math::

   c = ab.

.. picture:: 0039.g2.svg
   :alt: Fig. 21 — Geometric definition of segment product c = ab via parallel lines across a right angle at O
   :caption: **Fig. 21.** Geometric construction of the segment product :g:`ab <0039.g2:ab>` from unit segment :g:`1 <0039.g2:1>`, :g:`a <0039.g2:a>`, and :g:`b <0039.g2:b>`.

We wish above all to prove that for the multiplication of segments just defined, the *commutative* law

.. math::

   ab = ba

is valid. For this purpose we first construct the segment :g:`ab <0040.g1:ab>` in the manner stipulated above. Further, we lay off upon the first side :g:`Ob <0040.g1:[ O b ]>` of the :g:`right angle <0040.g1:< b O bv )>` the segment :g:`a <0040.g1:a>` and upon the other side :g:`Ob′ <0040.g1:[ O bv ]>` the segment :g:`b <0040.g1:bv>`, join the endpoint of the segment :g:`1 <0040.g1:1>` with the endpoint of :g:`b <0040.g1:bv>` on the other side by a :g:`straight line <0040.g1:/ 1 bv />`, and draw through the endpoint of :g:`a <0040.g1:a>` on the first side a :g:`parallel <0040.g1:/ a ab />` to this straight line: it cuts off upon the other side the segment :math:`ba`; indeed, as Figure 22 shows, because of the parallelism of the dotted auxiliary lines :g:`(a, a) <0040.g1:/ a av />` and :g:`(b, b) <0040.g1:/ b bv />`, this segment :math:`ba` coincides by :term:`Pascal's Theorem <pascalscher-satz>` (Theorem 21) with the segment :g:`ab <0040.g1:ab>` previously constructed.

.. picture:: 0040.g1.svg
   :alt: Fig. 22 — Proof of commutativity ab = ba by Pascal's Theorem using right-angle legs bearing a, 1, b and a, ab, b with dotted 45-degree auxiliary parallels
   :caption: **Fig. 22.** Proof of the commutative law :math:`ab = ba` via Pascal's Theorem.

In order to prove for our multiplication of segments the *associative* law

.. math::

   a(bc) = (ab)c,

we first construct the segment :g:`d = bc <0040.g2:d>`, then :g:`da <0040.g2:da>`, next the segment :g:`e = ba <0040.g2:e>`, and then :math:`ec`. That the endpoints of :g:`da <0040.g2:da>` and :math:`ec` coincide is again immediately evident from Figure 23 on the basis of Pascal's Theorem (with :g:`(1, b) <0040.g2:/ 1 b />` :math:`\parallel` :g:`(c, d) <0040.g2:/ c d />` :math:`\parallel` :g:`(a, e) <0040.g2:/ a e />`, :g:`(1, d) <0040.g2:/ 1 d />` :math:`\parallel` :g:`(a, da) <0040.g2:/ a da />`, and :g:`(1, e) <0040.g2:/ 1 e />` :math:`\parallel` :g:`(c, da) <0040.g2:/ c da />`), and by employing the commutative law already proved, the above formula for the associative law of segment multiplication follows immediately.

.. picture:: 0040.g2.svg
   :alt: Fig. 23 — Proof of associativity a(bc) = (ab)c by Pascal's Theorem using d = bc, e = ba, and da = (bc)a
   :caption: **Fig. 23.** Proof of the associative law :math:`a(bc) = (ab)c` via Pascal's Theorem.

Finally, the *distributive* law

.. math::

   a(b + c) = ab + ac

also holds in our calculus of segments. To prove it, we construct the segments :g:`ab <0041.g1:ab>`, :g:`ac <0041.g1:ac>`, and :g:`a(b + c) <0041.g1:abc>`, and then draw through the endpoint of the segment :g:`c <0041.g1:c>` (see Figure 24) a :g:`parallel <0041.g1:/ c Q />` to the other side of the :g:`right angle <0041.g1:< bc O abc )>`. The congruence of the two right-angled triangles shaded in Figure 24 (:g:`first triangle <0041.g1:T1>` and :g:`second triangle <0041.g1:T2>`) and the application of the theorem on the equality of opposite sides in a :g:`parallelogram <0041.g1:< ac a(b+c) Q c >>` then furnish the desired proof.

.. picture:: 0041.g1.svg
   :alt: Fig. 24 — Proof of distributivity a(b + c) = ab + ac using four parallel sloped lines, two congruent shaded right triangles, and a parallelogram
   :caption: **Fig. 24.** Proof of the distributive law :math:`a(b + c) = ab + ac`.

If :math:`b` and :math:`c` are any two arbitrary segments, there always exists a segment :math:`a` such that :math:`c = ab`; this segment :math:`a` is denoted by :math:`\frac{c}{b}` and is called the *quotient* of :math:`c` by :math:`b`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
