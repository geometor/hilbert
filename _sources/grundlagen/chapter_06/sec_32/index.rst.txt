:layout: book
:canonical_id: § 32
:breadcrumb_title: § 32
:order: 32
:folios: 0078
:page: 72
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves Theorem 38, demonstrating that in any Archimedean ordered number system satisfying laws 1 to 11 and 13 to 17 of section 13, the commutative law of multiplication follows necessarily from the remaining laws of arithmetic.
:card_image: ../../chapter_03/sec_14/0037.g1.svg
:media_style: vector

.. _grundlagen-en-s32:

§ 32. The Commutative Law of Multiplication in an Archimedean Number System
===========================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

The proofs of Theorems 36 and 37 rest essentially upon certain mutual relations holding among the rules of calculation and fundamental facts of arithmetic, the knowledge of which appears to be of interest on its own account. We establish the following two theorems:

.. _grundlagen-en-thm-38:

**Theorem 38.** *For an Archimedean number system, the commutative law of multiplication is a necessary consequence of the remaining laws of calculation; that is, if a number system possesses the properties* 1–11, 13–17 *enumerated in § 13, it necessarily follows that it also satisfies formula* 12.

**Proof.** First we observe that if :math:`a` is any number of the number system and

.. math::

   n = 1 + 1 + \cdots + 1

is a positive rational integer, then the commutative law of multiplication always holds for :math:`a` and :math:`n`; for we have

.. math::

   an = a(1 + 1 + \cdots + 1) = a \cdot 1 + a \cdot 1 + \cdots + a \cdot 1 = a + a + \cdots + a

and likewise

.. math::

   na = (1 + 1 + \cdots + 1)a = 1 \cdot a + 1 \cdot a + \cdots + 1 \cdot a = a + a + \cdots + a.

Now suppose, contrary to our assertion, that :math:`a, b` are two numbers of the number system for which the commutative law of multiplication does not hold. We may then, as is readily seen, make the assumptions

.. math::

   a > 0, \quad b > 0, \quad ab - ba > 0.

By requirement 6 in § 13 there exists a number :math:`c \; (> 0)` such that

.. math::

   (a + b + 1)c = ab - ba.

Finally, we choose a number :math:`d` satisfying simultaneously the inequalities

.. math::

   d > 0, \quad d < 1, \quad d < c,

and denote by :math:`m` and :math:`n` two rational integers :math:`\geqq 0` such that

.. math::

   md < a \leqq (m + 1)d \quad \text{and respectively} \quad nd < b \leqq (n + 1)d.

The existence of such integers :math:`m, n` is an immediate consequence of the :term:`Archimedean theorem <archimedisches-axiom>` (Theorem 17 in § 13). Bearing in mind the remark at the opening of this proof, we obtain from the latter inequalities by multiplication

.. math::

   \begin{aligned}
   ab &\leqq mnd^2 + (m + n + 1)d^2, \\
   ba &> mnd^2,
   \end{aligned}

and hence by subtraction

.. math::

   ab - ba \leqq (m + n + 1)d^2.

Now we have

.. math::

   md < a, \quad nd < b, \quad d < 1,

and consequently

.. math::

   (m + n + 1)d < a + b + 1,

that is,

.. math::

   ab - ba < (a + b + 1)d,

or, since :math:`d < c`,

.. math::

   ab - ba < (a + b + 1)c.

This inequality contradicts the determination of the number :math:`c`, and the proof of Theorem 38 is thereby complete.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
