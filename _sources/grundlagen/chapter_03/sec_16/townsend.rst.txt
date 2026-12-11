:layout: book
:type: translation
:language: en
:canonical_id: § 16 (Townsend 1902)
:breadcrumb_title: § 16 (1902)
:order: 16
:folios: 0041, 0042, 0043
:page: 35–37
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s16:

§ 16: Proportion and the Theorems of Similitude
===============================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

By aid of the preceding algebra of segments, we can establish :ref:`Euclid's theory of proportion <euclid:book-v>` in a manner free from objections and without making use of the axiom of Archimedes.

If :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>`, :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` are any four segments whatever, the proportion

.. math::

   a:b=a':b'

expresses nothing else than the validity of equation

.. math::

   ab'=ba'.

**Definition**. Two triangles are called *similar* when the corresponding angles are congruent.

.. _grundlagen-townsend-thm-22:

**Theorem 22.** If :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>` and :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` are homologous sides of two similar triangles, we have the proportion

.. math::

   a:b=a':b'

**Proof.** We shall first consider the special case where the angle included between :g:`a <0042.g1:a>` and :g:`b <0042.g1:b>` and the one included between :g:`a' <0042.g1:a1>` and :g:`b' <0042.g1:b1>` are right angles.

Moreover, we shall assume that the two triangles are laid off in one and the same right angle. Upon one of the sides of this right angle, we lay off from the vertex :math:`0` the segment :g:`1 <0042.g1:1>`, and through the extremity of this segment, we draw a straight line parallel to the hypotenuses of the two triangles.

This parallel determines upon the other side of the right angle :g:`a <0042.g1:a>` segment :g:`e <0042.g1:e>`. Then, according to our definition of the product of two segments, we have

.. math::

   b = ea,\ b' = ea',

from which we obtain

.. math::

   ab'=ba',

that is to say,

.. math::

   a:b=a':b'.

.. picture:: 0042.g1.svg
   :alt: Fig. 25 — Special right-triangle case of Theorem 22
   :caption: **Fig. 25.**

Let us now return to the general case. In each of the two similar triangles, find the point of intersection of the bisectors of the three angles. Denote these points by :g:`S <0042.g2:S>` and :g:`S'`. From these points let fall upon the sides of the triangles the perpendiculars :g:`r <0042.g2:ra>` and :math:`r'`, respectively. Denote the segments thus determined upon the sides of the triangles by

.. math::

   a_b, a_c, b_c, b_a, c_a, c_b

and

.. math::

   a'_b, a'_c, b'_c, b'_a, c'_a, c'_b,

.. picture:: 0042.g2.svg
   :alt: Fig. 26 — General-triangle case of Theorem 22 via incenter S and inradius r
   :caption: **Fig. 26.**

respectively. The special case of our proposition, demonstrated above, gives us then the following proportions:

.. math::

   \begin{aligned}
   a_b:r = a'_b:r', &\; \ \; b_c:r=b'_c:r', \\
   a_c:r = a'_c:r', &\; \ \; b_a:r=b'_a:r'.
   \end{aligned}

By aid of the distributive law, we obtain from these proportions the following:

.. math::

   a: r = a': r, \quad b: r = b': r'.

Consequently, by virtue of the commutative law of multiplication, we have

.. math::

   a:b=a':b'.

From the theorem just demonstrated, we can easily deduce the fundamental theorem in the theory of proportion. This theorem may be stated as follows:

.. _grundlagen-townsend-thm-23:

**Theorem 23.** If two parallel lines cut from the sides of an arbitrary angle the segments :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>` and :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` respectively, then we have always the proportion

.. math::

   a: b = a': b'.

Conversely, if the four segments :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>`, :g:`a' <0042.g1:a1>`, :g:`b <0042.g1:b>` fulfill this proportion and if :g:`a <0042.g1:a>`, :g:`a' <0042.g1:a1>` and :g:`b <0042.g1:b>`, :g:`b' <0042.g1:b1>` are laid off upon the two sides respectively of an arbitrary angle, then the straight lines joining the extremities of :g:`a <0042.g1:a>` and :g:`b <0042.g1:b>` and of :g:`a' <0042.g1:a1>` and :g:`b' <0042.g1:b1>` are parallel to each other.

.. toctree::
   :hidden:

   de
   summary
   notes
