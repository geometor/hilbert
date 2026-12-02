:layout: book
:canonical_id: § 39
:breadcrumb_title: § 39
:order: 39
:folios: 0091, 0092, 0093, 0094
:page: 85–88
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves Theorem 44 for one-parameter constructions, establishing that a ruler-and-compass problem requiring n minimal square roots is solvable by straightedge and segment-transporter if and only if it possesses exactly 2ⁿ real solutions for all real parameter positions, and classifies regular polygons, Malfatti's problem, and Apollonius's tangency problem.
:card_image: ../sec_36/0085.g2.svg
:media_style: vector

.. _grundlagen-en-s39:

§ 39. Criterion for the Feasibility of Geometrical Constructions Using Straightedge and Segment-Transporter
===========================================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Let a problem of geometrical construction be given that is executable by means of the compass; we will then attempt to establish a criterion that permits one to judge directly from the analytic nature of the problem and its solutions whether the construction is also executable solely by means of straightedge and :term:`segment-transporter <streckenuebertrager>`. This investigation leads us to the following theorem:

.. _grundlagen-en-thm-44:

**Theorem 44.** *Let a problem of geometrical construction be given of such a nature that, in its analytic treatment, the coordinates of the sought points can be found from the coordinates of the given points solely by rational operations and by extracting square roots; let* :math:`n` *be the smallest number of square roots sufficient here to compute the coordinates of the points: then, in order that the given construction problem may also be carried out solely by drawing straight lines and laying off segments, it is necessary and sufficient that the geometric problem possess exactly* :math:`2^n` *real solutions for all positions of the given points—that is, for all values of the arbitrary parameters occurring in the coordinates of the given points.*

**Proof.** We prove this Theorem 44 exclusively for the case in which the coordinates of the given points are rational functions of *one* parameter :math:`p` with rational coefficients.

The necessity of the stated criterion is evident. To show that it is also sufficient, we assume this criterion to be fulfilled and consider first one of those :math:`n` square roots that is to be extracted *first* in computing the coordinates of the sought points. The expression under this square root is a rational function :math:`f_1(p)` of the parameter :math:`p` with rational coefficients; this rational function may never take negative values for arbitrary real parameter values :math:`p`, since otherwise, contrary to hypothesis, the given problem would necessarily have imaginary solutions for certain values of :math:`p`. From Theorem 43 we therefore conclude that :math:`f_1(p)` is representable as a quotient of sums of squares of integral rational functions.

Now the formulas

.. math::

   \begin{aligned}
   \sqrt{a^2 + b^2 + c^2} &= \sqrt{(\sqrt{a^2 + b^2})^2 + c^2}, \\
   \sqrt{a^2 + b^2 + c^2 + d^2} &= \sqrt{(\sqrt{a^2 + b^2 + c^2})^2 + d^2}, \\
   &\;\;\vdots
   \end{aligned}

show that in general extracting the square root of a sum of arbitrarily many squares can always be reduced to repeatedly extracting the square root of the sum of two squares.

Combining this remark with the preceding result, we recognize that the expression :math:`\sqrt{f_1(p)}` can certainly be constructed by means of straightedge and segment-transporter.

Next we consider one of the :math:`n` square roots that is to be extracted *in the second place* in computing the coordinates of the sought points. The expression under this square root is a rational function :math:`f_2(p, \sqrt{f_1})` of the parameter :math:`p` and the square root considered first; this function :math:`f_2` is likewise incapable of negative values for arbitrary real parameter values :math:`p` and for either sign of :math:`\sqrt{f_1}`, since otherwise, contrary to hypothesis, the given problem would also have to admit imaginary solutions among its :math:`2^n` solutions for certain values of :math:`p`. From this circumstance it follows that :math:`f_2` must satisfy a quadratic equation of the form

.. math::

   f_2^2 - \varphi_1(p)f_2 + \psi_1(p) = 0,

in which :math:`\varphi_1(p)` and :math:`\psi_1(p)` are necessarily rational functions of :math:`p` with rational coefficients that never assume negative values for real values of :math:`p`. From the latter quadratic equation we obtain

.. math::

   f_2 = \frac{f_2^2 + \psi_1(p)}{\varphi_1(p)}.

Now again by Theorem 43 the functions :math:`\varphi_1(p)` and :math:`\psi_1(p)` must be quotients of sums of squares of rational functions, while on the other hand, by what precedes, the expression :math:`f_2` is constructible by means of straightedge and segment-transporter; the expression found for :math:`f_2` thus shows that :math:`f_2` is a quotient of sums of squares of constructible functions. Hence the expression :math:`\sqrt{f_2}` can also be constructed by means of straightedge and segment-transporter.

Just like the expression :math:`f_2`, every other rational function :math:`\varphi_2(p, \sqrt{f_1})` of :math:`p` and :math:`\sqrt{f_1}` likewise proves to be a quotient of two sums of squares of constructible functions, provided this rational function :math:`\varphi_2` possesses the property of never assuming negative values for real parameter :math:`p` and for both signs of :math:`\sqrt{f_1}`.

This remark permits us to continue the line of reasoning just begun in the following manner.

Let :math:`f_3(p, \sqrt{f_1}, \sqrt{f_2})` be an expression that depends rationally upon the three arguments :math:`p, \sqrt{f_1}, \sqrt{f_2}` and whose square root is to be extracted *in the third place* in the analytic computation of the coordinates of the sought points. As before, we conclude that :math:`f_3` may never take negative values for arbitrary real values of :math:`p` and for both signs of :math:`\sqrt{f_1}` and :math:`\sqrt{f_2}`; this circumstance again shows that :math:`f_3` must satisfy a quadratic equation of the form

.. math::

   f_3^2 - \varphi_2(p, \sqrt{f_1})f_3 + \psi_2(p, \sqrt{f_1}) = 0,

in which :math:`\varphi_2` and :math:`\psi_2` denote rational functions of :math:`p` and :math:`\sqrt{f_1}` that are incapable of negative values for real values of :math:`p` and both signs of :math:`\sqrt{f_1}`. Since therefore :math:`\varphi_2` and :math:`\psi_2` are, by the preceding remark, quotients of two sums of squares of constructible expressions, the same follows for the expression

.. math::

   f_3 = \frac{f_3^2 + \psi_2(p, \sqrt{f_1})}{\varphi_2(p, \sqrt{f_1})},

and hence :math:`\sqrt{f_3}` is also constructible by means of straightedge and segment-transporter.

Continuing this mode of reasoning leads to the proof of Theorem 44 in the case considered of *one* parameter :math:`p`.

The general truth of Theorem 44 depends upon whether Theorem 43 can be correspondingly generalized to the case of several variables.

As an example of the application of Theorem 44, the regular polygons constructible by means of the compass may serve; in this case no arbitrary parameter :math:`p` occurs, and the expressions to be constructed all represent algebraic numbers. One sees easily that the criterion of Theorem 44 is fulfilled, and it thus follows that those regular polygons can also be constructed solely by drawing straight lines and laying off segments—a result that can also be drawn directly from the theory of cyclotomy (*Theorie der Kreisteilung*).

As for other construction problems familiar from elementary geometry, let it only be mentioned here that Malfatti's problem, though not the tangency problem of Apollonius, can be solved solely by means of straightedge and segment-transporter.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
