:layout: book
:canonical_id: § 27
:breadcrumb_title: § 27
:order: 27
:subtitle: The Equation of the Straight Line Based on the New Segment Calculus
:folios: 0069, 0070, 0071, 0072
:page: 63–66
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Coordinates in the Desarguesian plane and left-linear equations ax + by + c = 0 representing straight lines (Theorem 34).
:card_image: 0070.g1.svg
:media_style: vector

.. _grundlagen-en-s27:

§ 27
====

In §§ 24 to 26, by means of the axioms cited in § 24 and under the assumption that :term:`Desargues's theorem <desarguesscher-satz>` holds in the plane, we have introduced a :term:`segment calculus <streckenrechnung>` in which the commutative law of addition, the associative laws of addition and multiplication, and both distributive laws are valid. In the present section we shall show in what manner an analytic representation of the points and straight lines in the plane is possible on the basis of this segment calculus.

**Definition.** We designate the two adopted fixed straight lines through the point :g:`O <0070.g1:O>` in the plane as the :g:`X <0070.g1:X>`- and :g:`Y <0070.g1:Y>`-axes, and imagine any point :g:`P <0070.g1:P>` of the plane determined by the segments :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` obtained on the :g:`X <0070.g1:X>`- and :g:`Y <0070.g1:Y>`-axes, respectively, when one draws :g:`parallels <0070.g1:/ x P /; 0070.g1:/ y P />` through :g:`P <0070.g1:P>` to these axes. These segments :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` are called the *coordinates* of the point :g:`P <0070.g1:P>`. On the basis of the new segment calculus and with the aid of Desargues's theorem, we arrive at the following fact:

.. _grundlagen-en-thm-34:

.. enunciation::

   **Theorem 34.** *The coordinates* :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` *of the points on an arbitrary straight line always satisfy a segment equation of the form:*

   .. math::

      ax + by + c = 0;

   *in this equation the segments* :math:`a, b` *stand necessarily* **on the left** *of the coordinates* :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>`; *the segments* :math:`a, b` *are never both zero, and* :math:`c` *is an arbitrary segment.*

   *Conversely: every segment equation of the kind described always represents a straight line in the underlying planar geometry.*

**Proof.** We assume first that the straight line :g:`l <0070.g1:l>` passes through :g:`O <0070.g1:O>`. Further, let :g:`C <0070.g1:C>` be a definite point on :g:`l <0070.g1:l>` distinct from :g:`O <0070.g1:O>`, and let :g:`P <0070.g1:P>` be an arbitrary point on :g:`l <0070.g1:l>`; let :g:`C <0070.g1:C>` have coordinates :g:`OA <0071.g1:/ O A />`, :g:`OB <0070.g1:O; 0070.g1:B>` (with endpoints :g:`A <0070.g1:A>`, :g:`B <0070.g1:B>`) and let :g:`P <0070.g1:P>` have coordinates :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>`; we denote the straight line joining the endpoints of :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` by :g:`g <0070.g1:g>`. Finally, through the endpoint of the segment :g:`1 <0070.g1:1>` on the :g:`X <0070.g1:X>`-axis we draw a parallel :g:`h <0070.g1:h>` to :g:`AB <0070.g1:/ A B />`; let this parallel cut off the segment :g:`e <0070.g1:e>` on the :g:`Y <0070.g1:Y>`-axis.

.. picture:: 0070.g1.svg
   :alt: Fig. 46 — Equation ex = y of a straight line l through O in affine coordinates (X, Y) with points C = (OA, OB), P = (x, y), and parallels h ∥ AB ∥ g
   :caption: **Fig. 46.** Line :g:`l <0070.g1:l>` through :g:`O <0070.g1:O>` in affine coordinates :g:`X <0070.g1:X>`, :g:`Y <0070.g1:Y>`: :g:`g <0070.g1:g>` :math:`\parallel` :g:`AB <0070.g1:/ A B />` :math:`\parallel` :g:`h <0070.g1:h>` yields :math:`ex = y`.

From the second statement of Desargues's theorem it follows easily that the straight line :g:`g <0070.g1:g>` always runs parallel to :g:`AB <0070.g1:/ A B />`. Since thus :g:`g <0070.g1:g>` is also always parallel to :g:`h <0070.g1:h>`, there follows for the coordinates :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` of the arbitrary point :g:`P <0070.g1:P>` on :g:`l <0070.g1:l>` the segment equation

.. math::

   ex = y.

Now let :g:`l′ <0071.g1:l1>` be an arbitrary straight line in our plane; let it cut off on the :g:`X <0071.g1:X>`-axis the segment :math:`c =` :g:`OO′ <0071.g1:/ O O1 />`. We further draw the straight line :g:`l <0071.g1:l>` through :g:`O <0071.g1:O>` parallel to :g:`l′ <0071.g1:l1>`. Let :g:`P′ <0071.g1:P1>` be an arbitrary point on :g:`l′ <0071.g1:l1>`; let the :g:`parallel <0071.g1:/ B P1 />` through :g:`P′ <0071.g1:P1>` to the :g:`X <0071.g1:X>`-axis meet the straight line :g:`l <0071.g1:l>` at :g:`P <0071.g1:P>` and cut off on the :g:`Y <0071.g1:Y>`-axis the segment :math:`y = OB` (endpoint :g:`B <0071.g1:B>`); further, let the parallels through :g:`P <0071.g1:P>` and :g:`P′ <0071.g1:P1>` to the :g:`Y <0071.g1:Y>`-axis cut off on the :g:`X <0071.g1:X>`-axis the segments :g:`x = <0070.g1:x>` :g:`OA <0071.g1:/ O A />` and :g:`x' = <0071.g1:x1>` :g:`OA′ <0071.g1:/ O A1 />`.

We now wish to prove that the segment equation

.. math::

   x' = x + c

holds. To this end we draw :g:`O′C <0071.g1:/ O1 C />` parallel to the unit line, further :g:`CD <0071.g1:/ C D />` parallel to the :g:`X <0071.g1:X>`-axis and :g:`AD <0071.g1:/ A D />` parallel to the :g:`Y <0071.g1:Y>`-axis; then our assertion amounts to saying that

.. math::

   A'D \;\text{must be parallel to}\; O'C.

.. picture:: 0071.g1.svg
   :alt: Fig. 47 — Hans von Schaper's proof of translation x′ = x + c for a general line l′ ∥ l with hatched triangles ACD and C′A′O′
   :caption: **Fig. 47.** Translation :math:`x' = x + c` for an arbitrary line :g:`l′ <0071.g1:l1>` :math:`\parallel` :g:`l <0071.g1:l>`: triangles :g:`OCP <0071.g1:< O C P >>`, :g:`O′C′P′ <0071.g1:< O1 C1 P1 >>` and hatched triangles :g:`ACD <0071.g1:< A C D >>`, :g:`C′A′O′ <0071.g1:< O1 A1 C1 >>` yield :g:`A′D <0071.g1:/ A1 D />` :math:`\parallel` :g:`O′C <0071.g1:/ O1 C />`.

We also construct :g:`D′ <0071.g1:D1>` as the intersection point of the straight lines :g:`CD <0071.g1:/ C D />` and :g:`A′P′ <0071.g1:/ A1 D1 />`, and draw :g:`O′C′ <0071.g1:/ O1 C1 />` parallel to the :g:`Y <0071.g1:Y>`-axis.

Since in the triangles :g:`OCP <0071.g1:< O C P >>` and :g:`O′C′P′ <0071.g1:< O1 C1 P1 >>` the straight lines joining corresponding vertices run parallel, it follows by means of the second statement of Desargues's theorem that

.. math::

   CP \;\text{must be parallel to}\; C'P';

in the same way, consideration of the triangles :g:`ACP <0071.g1:A; 0071.g1:C; 0071.g1:P>` and :g:`A'C'P' <0071.g1:A1; 0071.g1:C1; 0071.g1:P1>` teaches that

.. math::

   AC \;\text{is parallel to}\; A'C'.

Since thus in the triangles :g:`ACD <0071.g1:< A C D >>` and :g:`C′A′O′ <0071.g1:< O1 A1 C1 >>` the corresponding sides run parallel to one another, the straight lines :g:`AC' <0071.g1:A; 0071.g1:C1>`, :g:`CA' <0071.g1:C; 0071.g1:A1>`, :g:`DO' <0071.g1:D; 0071.g1:O1>` meet in a single point, and consideration of the two triangles :g:`C'A'D <0071.g1:C1; 0071.g1:A1; 0071.g1:D>` and :g:`ACO' <0071.g1:A; 0071.g1:C; 0071.g1:O1>` then shows that :g:`A′D <0071.g1:/ A1 D />` and :g:`CO′ <0071.g1:/ O1 C />` are parallel to one another.

From the two segment equations found thus far,

.. math::

   ex = y \quad \text{and} \quad x' = x + c,

there follows immediately the further equation

.. math::

   ex' = y + ec.

Finally, if we denote by :math:`n` the segment which, added to the segment :g:`1 <0070.g1:1>`, yields the segment :math:`0`, then as one easily proves, there follows from the last equation

.. math::

   ex' + ny + nec = 0,

and this equation is of the form asserted by Theorem 34.

We now recognize the second statement of Theorem 34 without difficulty as true; for every given segment equation

.. math::

   ax + by + c = 0

can evidently be brought into the form found above,

.. math::

   ex + ny + nec = 0,

by left-sided multiplication by a suitable segment.

Let it also be expressly noted that under our assumptions a segment equation of the form

.. math::

   xa + yb + c = 0,

in which the segments :math:`a, b` stand *on the right* of the coordinates :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>`, does *not* in general represent a straight line.

In § 30 we shall make an important application of Theorem 34.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
