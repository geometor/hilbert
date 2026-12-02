:layout: book
:canonical_id: § 33
:breadcrumb_title: § 33
:order: 33
:folios: 0079, 0080
:page: 73–74
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves Theorem 39 by constructing the countable non-Archimedean Desarguesian number system Omega(s, t) of iterated formal Laurent series whose multiplication fails to commute, governed in the 1899 edition by the twist relation ts = -st.
:card_image: ../../chapter_03/sec_14/0037.g1.svg
:media_style: vector

.. _grundlagen-en-s33:

§ 33. The Commutative Law of Multiplication in a Non-Archimedean Number System
==============================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

.. _grundlagen-en-thm-39:

**Theorem 39.** *For a non-Archimedean number system, the commutative law of multiplication is* **not** *a necessary consequence of the remaining laws of calculation; that is, there exists a number system possessing the properties* 1–11, 13–16 *enumerated in § 13—a* :term:`Desarguesian number system <desarguessches-zahlensystem>` *in the sense of § 28—in which the commutative law* (12) *of multiplication does* **not** *hold.*

**Proof.** Let :math:`t` be a parameter and :math:`T` any expression with a finite or infinite number of terms of the form

.. math::

   T = r_0 t^n + r_1 t^{n+1} + r_2 t^{n+2} + r_3 t^{n+3} + \cdots;

here let :math:`r_0 \; (\neq 0), r_1, r_2, \dots` denote arbitrary rational numbers, and let :math:`n` be an arbitrary rational integer :math:`\gtreqless 0`. Further, let :math:`s` be another parameter and :math:`S` any expression with a finite or infinite number of terms of the form

.. math::

   S = s^m T_0 + s^{m+1} T_1 + s^{m+2} T_2 + \cdots;

here let :math:`T_0 \; (\neq 0), T_1, T_2, \dots` denote arbitrary expressions of the form :math:`T`, and let :math:`m` again be an arbitrary rational integer :math:`\gtreqless 0`. We regard the totality of all expressions of the form :math:`S` as a complex number system :math:`\Omega(s, t)`, in which we lay down the following rules of calculation: one calculates with :math:`s` and :math:`t` as with parameters according to rules 7–11 in § 13, while in place of rule 12 one always applies the formula [#fn_en_s33_1]_

.. math::

   (1) \qquad ts = -st.

Now if :math:`S', S''` are any two expressions of the form :math:`S`,

.. math::

   \begin{aligned}
   S' &= s^{m'} T'_0 + s^{m'+1} T'_1 + s^{m'+2} T'_2 + \cdots, \\
   S'' &= s^{m''} T''_0 + s^{m''+1} T''_1 + s^{m''+2} T''_2 + \cdots,
   \end{aligned}

then by combining terms one can evidently form a new expression :math:`S' + S''` which is again of the form :math:`S` and at the same time uniquely determined; this expression :math:`S' + S''` is called the *sum* of the numbers represented by :math:`S', S''`.

By term-by-term multiplication of the two expressions :math:`S', S''`, we arrive first at an expression of the form

.. math::

   \begin{aligned}
   S' S'' &= s^{m'} T'_0 s^{m''} T''_0 + (s^{m'} T'_0 s^{m''+1} T''_1 + s^{m'+1} T'_1 s^{m''} T''_0) \\
   &\quad + (s^{m'} T'_0 s^{m''+2} T''_2 + s^{m'+1} T'_1 s^{m''+1} T''_1 + s^{m'+2} T'_2 s^{m''} T''_0) + \cdots.
   \end{aligned}

Upon applying formula (1), this expression clearly becomes a uniquely determined expression of the form :math:`S`; let this latter be called the *product* of the number represented by :math:`S'` into the number represented by :math:`S''`.

With the mode of calculation thus stipulated, the validity of the rules of calculation 1–5 in § 13 is immediately evident. Nor is the validity of prescription 6 in § 13 difficult to see. To this end, suppose that

.. math::

   S' = s^{m'} T'_0 + s^{m'+1} T'_1 + s^{m'+2} T'_2 + \cdots

and

.. math::

   S''' = s^{m'''} T'''_0 + s^{m'''+1} T'''_1 + s^{m'''+2} T'''_2 + \cdots

are given expressions of the form :math:`S`, and recall that in accordance with our stipulations the leading coefficient :math:`r'_0` from :math:`T'_0` must be distinct from :math:`0`. Comparing like powers of :math:`s` on both sides of an equation

.. math::

   (2) \qquad S' S'' = S''',

we find in a uniquely determined way first an integer :math:`m''` as exponent and then in succession certain expressions

.. math::

   T''_0, \; T''_1, \; T''_2, \; \dots

such that the expression

.. math::

   S'' = s^{m''} T''_0 + s^{m''+1} T''_1 + s^{m''+2} T''_2 + \cdots

satisfies equation (2) under formula (1); this establishes the desired proof.

Finally, to make possible the ordering of the numbers of our number system :math:`\Omega(s, t)`, we adopt the following stipulations. Let a number of the system be called :math:`<` or :math:`> 0` according as, in the expression :math:`S` that represents it, the first coefficient :math:`r_0` of :math:`T_0` turns out to be :math:`<` or :math:`> 0`. Given any two numbers :math:`a` and :math:`b` of the complex number system, let :math:`a < b` or :math:`a > b` respectively according as :math:`a - b < 0` or :math:`> 0`. It is immediately evident that under these stipulations rules 13–16 in § 13 are valid; that is, :math:`\Omega(s, t)` is a Desarguesian number system (cf. § 28).

Prescription 12 in § 13 is, as equation (1) shows, *not* fulfilled for our complex number system :math:`\Omega(s, t)`, and the truth of Theorem 39 is thus completely established.

In agreement with Theorem 38, the :term:`Archimedean theorem <archimedisches-axiom>` (Theorem 17 in § 13) does not hold for the number system :math:`\Omega(s, t)` just constructed.

Let it also be noted that the number system :math:`\Omega(s, t)`—just like the number systems :math:`\Omega` and :math:`\Omega(t)` used in § 9 and § 12—contains only a countable set of numbers.

.. [#fn_en_s33_1] *Editorial note:* The 1899 Teubner *editio princeps* (p. 74, folio ``0080``) unambiguously prints equation (1) as :math:`ts = -st`. Because the minus sign reverses the sign of products such as :math:`t \cdot s = -st < 0` for positive :math:`t, s > 0` (violating order law 15 of § 13), :person:`Hilbert <hilbert>` corrected equation (1) to :math:`ts = 2st` in the 1900 French edition (:cite:`Laugel 1900 <hilbert:1900:french>`) and the 1902 English edition (:cite:`Townsend 1902 <hilbert:1902:en>`).

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
