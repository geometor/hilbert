:layout: book
:type: translation
:language: en
:canonical_id: § 32 (Townsend 1902)
:breadcrumb_title: § 32 (1902)
:order: 32
:folios: 0078
:page: 72
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s32:

§ 32: The Commutative Law of Multiplication for an Archimedean Number System
============================================================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

The demonstration of theorems 36 and 37 rests essentially upon certain mutual relations concerning the laws of operation and the fundamental propositions of arithmetic, a knowledge of which is of itself of interest. We will state the two following theorems.

.. _grundlagen-en-thm-38:

**Theorem 38.** For an archimedean number system, the commutative law of multiplication is a necessary consequence of the remaining laws of operation; that is to say, if a number system possesses the properties 1–11, 13–17 given in § 13, it follows necessarily that this system satisfies also formula 12.

**Proof**. Let us observe first of all that, if :math:`a` is an arbitrary number of the system, and, if

.. math::

   n = 1+1+\cdots+1

is a positive integral rational number, then for :math:`n` and :math:`a` the commutative law of multiplication always holds. In fact, we have

.. math::

   \begin{aligned}
   an &= a(1+ 1 + \cdots +1) \\
   &= a \cdot 1 + a\cdot 1 +\cdots +a\cdot 1\\
   &= a + a +\cdots +a
   \end{aligned}

and likewise

.. math::

   \begin{aligned}
   na &= (1+ 1 + \cdots +1)a \\
   &= 1 \cdot a + 1\cdot a + \cdots + 1\cdot a\\
   &= a + a +\cdots +a.
   \end{aligned}

Suppose now, in contradiction to our hypothesis, :math:`a, b` to be numbers of this system, for which the commutative law of multiplication does not hold. It is then at once evident that we may make the assumption that we have

.. math::

   a> 0 \text{, } b > 0 \text{, } ab-ba > 0.

By virtue of condition 6 of § 13, there exists a number :math:`c(> 0)`, such that

.. math::

   (a+b+1) c = ab-ba.

Finally, if we select a number :math:`d`, satisfying simultaneously the inequalities

.. math::

   d> 0 \text{, } d < 1 \text{, } d<c,

and denote by :math:`m` and :math:`n` two such integral rational numbers :math:`\ge 0` that we have respectively

.. math::

   md < a \le (m+1) d

and

.. math::

   nd < b \le (n+1) d

then the existence of the numbers :math:`m` and :math:`n` is an immediate consequence of the theorem of Archimedes (theorem 17, § 13). Recalling now the remark made at the beginning of this proof, we have by the multiplication of the last inequalities

.. math::

   \begin{aligned}
   ab &\le mnd^2 + (m+n+1)d^2\\
   ba &> mnd^2,
   \end{aligned}

and, hence, by subtraction

.. math::

   ab-ba \le (m+n+1)d^2.

We have, however,

.. math::

   md<a \text{, } nd<b, \text{, } d<1

and, consequently,

.. math::

   (m+n+1)d<a+b+1;

i.e.,

.. math::

   ab-ba<(a+b+1)d,

or, since :math:`d<c`, we have

.. math::

   ab-ba<(a+b+1)c.

This inequality stands in contradiction to the definition of the number :math:`c`, and, hence, the validity of the theorem 38 follows.

.. toctree::
   :hidden:

   de
   summary
   notes
