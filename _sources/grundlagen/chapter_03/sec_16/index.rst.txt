:layout: book
:canonical_id: § 16
:breadcrumb_title: § 16
:order: 16
:folios: 0041, 0042, 0043
:page: 35–37
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Defines proportion algebraically from the segment calculus without Archimedes's Axiom and proves the Fundamental Theorems of Similitude and Proportion (Theorems 22 and 23), first for right triangles and then generally via the triangle incenter.
:card_image: 0042.g1.svg
:media_style: vector

.. _grundlagen-en-s16:

§ 16: Proportions and the Theorems of Similitude
================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

With the aid of the :term:`calculus of segments <streckenrechnung>` just set forth, :person:`Euclid <euclid>`\ ’s :ref:`theory of proportion <euclid:book-v>` can be established unobjectionably and without the :term:`Axiom of Archimedes <archimedisches-axiom>` in the following manner.

**Explanation.** (:term:`Erklärung <erklaerung>`.) If :math:`a, b, a', b'` are any four :term:`segments <strecke>`, then the *proportion*

.. math::

   a : b = a' : b'

shall signify nothing other than the segment equation

.. math::

   ab' = ba'.

**Definition.** Two triangles are called *similar* when corresponding angles in them are congruent.

.. _grundlagen-en-thm-22:

**Theorem 22.** *If* :math:`a, b` *and* :math:`a', b'` *are corresponding sides in two similar triangles, then the proportion*

.. math::

   a : b = a' : b'

*holds.*

**Proof.** We first consider the special case in which the angles included by :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>` and :g:`a′ <0042.g1:a1>`, :g:`b′ <0042.g1:b1>` are right angles in both triangles, and we conceive of both triangles as laid off inside one and the same :g:`right angle <0042.g1:< a1 O b1 )>`. We then lay off from the vertex :g:`O <0042.g1:O>` along the one side :g:`Oa′ <0042.g1:[ O a1 ]>` the segment :g:`1 <0042.g1:1>`, and draw through the endpoint of this segment :g:`1 <0042.g1:1>` the :g:`parallel <0042.g1:/ 1 e />` to the two hypotenuses :g:`(a, b) <0042.g1:/ a b />` and :g:`(a′, b′) <0042.g1:/ a1 b1 />`; let this parallel cut off upon the other side :g:`Ob′ <0042.g1:[ O b1 ]>` the segment :g:`e <0042.g1:e>`; then, by our definition of the segment product,

.. math::

   b = ea, \quad b' = ea';

consequently we have

.. math::

   ab' = ba',

that is,

.. math::

   a : b = a' : b'.

.. picture:: 0042.g1.svg
   :alt: Fig. 25 — Special right-triangle case of Theorem 22 with both triangles placed in the same right angle at O and parallel hypotenuses (1, e) ∥ (a, b) ∥ (a′, b′)
   :caption: **Fig. 25.** Right-triangle case of Theorem 22 with parallel hypotenuses :g:`(1, e) <0042.g1:/ 1 e />`, :g:`(a, b) <0042.g1:/ a b />`, and :g:`(a′, b′) <0042.g1:/ a1 b1 />`.

We now return to the general case. In each of the two similar triangles (:g:`Fig. 26 <0042.g2:< A B C >>`), we construct the intersection point :g:`S <0042.g2:S>` (respectively :math:`S'`) of the :g:`three <0042.g2:/ A S />` :g:`angle <0042.g2:/ B S />` :g:`bisectors <0042.g2:/ C S />`, and drop from it the three perpendiculars :g:`r <0042.g2:ra>`, :g:`r <0042.g2:rb>`, :g:`r <0042.g2:rc>` (respectively :math:`r'`) onto the sides of the triangle; we denote the segments arising upon these sides by

.. math::

   a_b, \; a_c, \; b_c, \; b_a, \; c_a, \; c_b

and

.. math::

   a'_b, \; a'_c, \; b'_c, \; b'_a, \; c'_a, \; c'_b,

respectively (in the figure: :g:`a_b <0042.g2:ab>`, :g:`a_c <0042.g2:ac>`, :g:`b_c <0042.g2:bc>`, :g:`b_a <0042.g2:ba>`, :g:`c_a <0042.g2:ca>`, :g:`c_b <0042.g2:cb>`).

.. picture:: 0042.g2.svg
   :alt: Fig. 26 — General-triangle case of Theorem 22 showing angle-bisector intersection (incenter) S, three perpendicular inradii r, and the six tangent side segments ab, ac, bc, ba, ca, cb
   :caption: **Fig. 26.** General-triangle decomposition via the incenter :g:`S <0042.g2:S>` and inradii :g:`r <0042.g2:rb>` into six right-angled triangles.

The special case of our theorem proved above then yields the proportions

.. math::

   \begin{aligned}
   a_b : r &= a'_b : r', & b_c : r &= b'_c : r', \\
   a_c : r &= a'_c : r', & b_a : r &= b'_a : r';
   \end{aligned}

from these we infer by means of the distributive law

.. math::

   a : r = a' : r', \quad b : r = b' : r',

and consequently, with regard to the commutative law of multiplication,

.. math::

   a : b = a' : b'.

From Theorem 22 just proved, we easily derive the fundamental theorem in the theory of proportions, which reads as follows:

.. _grundlagen-en-thm-23:

**Theorem 23.** *If two parallel lines cut off upon the sides of an arbitrary angle the segments* :math:`a, b` *and* :math:`a', b'` *respectively, then the proportion*

.. math::

   a : b = a' : b'

*holds.*

*Conversely, if four segments* :math:`a, b, a', b'` *satisfy this proportion, and* :math:`a, a'` *and* :math:`b, b'` *are laid off respectively upon the two sides of an arbitrary angle, then the straight lines joining the endpoints of* :math:`a, b` *and of* :math:`a', b'` *are parallel to each other.*

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
