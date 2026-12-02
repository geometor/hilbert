:layout: book
:canonical_id: § 13
:breadcrumb_title: § 13
:order: 13
:folios: 0032, 0033, 0034
:page: 26–28
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Introduces complex number systems through seventeen algebraic axioms covering field operations, linear ordering, and the Archimedean property, framing the logical dependence questions of Chapters III and VI.
:card_image: ../sec_14/0034.g1.svg
:media_style: vector

.. _grundlagen-en-s13:

§ 13: Complex Number Systems
============================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

At the beginning of this chapter we wish to set forth a few brief explanations concerning complex number systems, which will later be useful to us especially for facilitating the exposition.

The real numbers in their totality form a system of things with the following properties:

**Theorems of Connection (1–12):**

**1.** From the number :math:`a` and the number :math:`b` there arises by “addition” a definite number :math:`c`, in symbols

.. math::

   a + b = c \quad \text{or} \quad c = a + b.

**2.** There exists a definite number—let it be called :math:`0`—such that for every :math:`a` we have simultaneously

.. math::

   a + 0 = a \quad \text{and} \quad 0 + a = a.

**3.** When :math:`a` and :math:`b` are given numbers, there always exists one and only one number :math:`x` and also one and only one number :math:`y` such that

.. math::

   a + x = b \quad \text{and} \quad y + a = b, \quad \text{respectively.}

**4.** From the number :math:`a` and the number :math:`b` there arises in yet another way, by “multiplication,” a definite number :math:`c`, in symbols

.. math::

   ab = c \quad \text{or} \quad c = ab.

**5.** There exists a definite number—let it be called :math:`1`—such that for every :math:`a` we have simultaneously

.. math::

   a \cdot 1 = a \quad \text{and} \quad 1 \cdot a = a.

**6.** When :math:`a` and :math:`b` are arbitrarily given numbers and :math:`a` is not :math:`0`, there always exists one and only one number :math:`x` and also one and only one number :math:`y` such that

.. math::

   ax = b \quad \text{and} \quad ya = b, \quad \text{respectively.}

When :math:`a, b, c` are arbitrary numbers, the following laws of calculation always hold:

.. math::

   \begin{aligned}
   \mathbf{7.}\quad a + (b + c) &= (a + b) + c \\
   \mathbf{8.}\quad a + b &= b + a \\
   \mathbf{9.}\quad a(bc) &= (ab)c \\
   \mathbf{10.}\quad a(b + c) &= ab + ac \\
   \mathbf{11.}\quad (a + b)c &= ac + bc \\
   \mathbf{12.}\quad ab &= ba.
   \end{aligned}

**Theorems of Order (13–16):**

**13.** When :math:`a, b` are any two distinct numbers, one definite one of them (say :math:`a`) is always greater (:math:`>`) than the other; the latter is then called the smaller, in symbols:

.. math::

   a > b \quad \text{and} \quad b < a.

**14.** If :math:`a > b` and :math:`b > c`, then also :math:`a > c`.

**15.** If :math:`a > b`, then also always

.. math::

   a + c > b + c \quad \text{and} \quad c + a > c + b.

**16.** If :math:`a > b` and :math:`c > 0`, then also always

.. math::

   ac > bc \quad \text{and} \quad ca > cb.

**Theorem of Archimedes (17):**

**17.** If :math:`a > 0` and :math:`b > 0` are any two arbitrary numbers, it is always possible to add :math:`a` to itself so many times that the resulting sum has the property

.. math::

   a + a + \dots + a > b.

A system of things that possesses only a part of the properties 1–17 shall be called a *complex number system* or simply a *number system*. A number system shall be called :term:`Archimedean <archimedisches-axiom>` or :term:`non-Archimedean <nicht-archimedische-geometrie>` according as it satisfies requirement 17 or does not.

Of the properties 1–17 set up above, some are consequences of the remaining ones. There arises the problem of investigating the logical dependence of these properties. In Chapter VI, § 32 and § 33, we shall answer two definite questions of the kind indicated on account of their geometric significance, and we wish here merely to point out that in any case the last requirement 17 is not a logical consequence of the remaining properties, since for example the complex number system :math:`\Omega(t)` considered in § 12 possesses all the properties 1–16 yet does not fulfill requirement 17.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
