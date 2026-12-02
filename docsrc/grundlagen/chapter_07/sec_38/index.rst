:layout: book
:canonical_id: § 38
:breadcrumb_title: § 38
:order: 38
:folios: 0088, 0089, 0090, 0091
:page: 82–85
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves Theorems 42 and 43, generalizing Fermat's four-square theorem to totally positive algebraic numbers in any number field k and proving that every positive-definite univariate rational polynomial is a quotient of two sums of squares of rational polynomials.
:card_image: ../sec_36/0085.g2.svg
:media_style: vector

.. _grundlagen-en-s38:

§ 38. Representation of Algebraic Numbers and Integral Rational Functions as Sums of Squares
============================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Further treatment of the question concerning the feasibility of geometrical constructions by means of straightedge and :term:`segment-transporter <streckenuebertrager>` requires several theorems of a number-theoretic and algebraic character which, as it seems to me, are also of interest in their own right.

According to *Fermat*, as is well known, every positive rational integer can be represented as a sum of four square numbers. This theorem of Fermat admits a remarkable generalization of the following kind:

**Definition.** Let :math:`k` be an arbitrary number field; let the degree of this field :math:`k` be called :math:`m`, and let the :math:`m - 1` number fields conjugate to :math:`k` be denoted by :math:`k', k'', \dots, k^{(m-1)}`. If it happens that among the :math:`m` fields :math:`k, k', \dots, k^{(m-1)}` one or more are composed entirely of real numbers, we call these fields themselves real; let these fields be, say, :math:`k, k', \dots, k^{(s-1)}`. A number :math:`\alpha` of the field :math:`k` is in this case called :term:`totally positive in k <total-positiv>` (*total positiv in* :math:`k`) if the :math:`s` numbers conjugate to :math:`\alpha` lying respectively in :math:`k, k', \dots, k^{(s-1)}` are all positive. If, on the other hand, imaginary numbers also occur in each of the :math:`m` fields :math:`k, k', \dots, k^{(m-1)}`, then every number :math:`\alpha` in :math:`k` is always called *totally positive*.

.. _grundlagen-en-thm-42:

**Theorem 42.** *Every totally positive number in* :math:`k` *can be represented as a sum of four squares whose bases are integral or fractional numbers of the field* :math:`k`.

The proof of this theorem presents considerable difficulties; it rests essentially upon the theory of relatively quadratic number fields which I have recently developed in several papers. [#fn_en_s38_1]_ Let attention be drawn here solely to that theorem of this theory which supplies the conditions for the solvability of a ternary Diophantine equation of the form [#fn_en_s38_2]_

.. math::

   \alpha\xi^2 + \beta\eta^2 + \gamma\zeta^2 = 0,

in which the coefficients :math:`\alpha, \beta, \gamma` denote given numbers in :math:`k` and :math:`\xi, \eta, \zeta` denote sought numbers in :math:`k`. The proof of Theorem 42 is accomplished by repeated application of the theorem just named.

From Theorem 42 there follow a series of theorems concerning the representation of rational functions of one variable with rational coefficients that never take negative values; I single out only the following theorem, which will be of service to us in the next section.

.. _grundlagen-en-thm-43:

**Theorem 43.** Let :math:`f(x)` denote an integral rational function of :math:`x` with rational numerical coefficients that never assumes negative values when arbitrary real values are substituted for :math:`x`: then :math:`f(x)` can always be represented as the quotient of two sums of squares in such a way that all the bases of these squares are integral rational functions of :math:`x` with rational coefficients.

**Proof.** Let us denote the degree of the given function :math:`f(x)` by :math:`m`; clearly this degree must in any case be even. For the case :math:`m = 0`, that is, when :math:`f(x)` is a rational number, the truth of Theorem 43 follows immediately from Fermat's theorem on the representation of a positive number as a sum of four square numbers. We now assume that the theorem has already been proved for functions of degree :math:`2, 4, 6, \dots, m - 2`, and then demonstrate its truth for the present case of a function of the :math:`m`-th degree in the following manner.

First we dispose briefly of the assumption that :math:`f(x)` splits into the product of two or more integral functions of :math:`x` with rational coefficients. If :math:`p(x)` is a function dividing :math:`f(x)` that cannot itself be further decomposed into a product of integral functions with rational coefficients, then from the assumed definite character of the function :math:`f(x)` it follows easily that the factor :math:`p(x)` must either occur in :math:`f(x)` raised to an even power, or else :math:`p(x)` is itself definite—that is, a function that never turns out negative for real values of :math:`x`. In the former case the quotient :math:`\frac{f(x)}{\{p(x)\}^2}`, and in the latter case both :math:`p(x)` and :math:`\frac{f(x)}{p(x)}`, are again definite functions, and these functions have an even degree :math:`< m`. By our inductive hypothesis, therefore, in the former case :math:`\frac{f(x)}{\{p(x)\}^2}` and in the latter case both :math:`p(x)` and :math:`\frac{f(x)}{p(x)}` are representable as quotients of sums of squares of the kind specified in Theorem 43; hence in both cases the function :math:`f(x)` necessarily admits the required representation as well.

We now treat the assumption that :math:`f(x)` cannot be decomposed into the product of two integral functions with rational coefficients. The equation :math:`f(\vartheta) = 0` then defines an algebraic number field :math:`k(\vartheta)` of the :math:`m`-th degree which, together with all of its conjugate fields, turns out to be imaginary. Since consequently, by the definition we placed before Theorem 42, every number lying in :math:`k(\vartheta)`—and thus in particular the number :math:`-1`—is totally positive in :math:`k(\vartheta)`, there exists by Theorem 42 a representation of the number :math:`-1` as a sum of :math:`4` squares of certain numbers in :math:`k(\vartheta)`; let

.. math::

   (1) \qquad -1 = \alpha^2 + \beta^2 + \gamma^2 + \delta^2,

where :math:`\alpha, \beta, \gamma, \delta` are integral or fractional numbers in :math:`k(\vartheta)`. We set

.. math::

   \begin{aligned}
   \alpha &= a_1 \vartheta^{m-1} + a_2 \vartheta^{m-2} + \cdots + a_m = \varphi(\vartheta), \\
   \beta &= b_1 \vartheta^{m-1} + b_2 \vartheta^{m-2} + \cdots + b_m = \psi(\vartheta), \\
   \gamma &= c_1 \vartheta^{m-1} + c_2 \vartheta^{m-2} + \cdots + c_m = \chi(\vartheta), \\
   \delta &= d_1 \vartheta^{m-1} + d_2 \vartheta^{m-2} + \cdots + d_m = \varrho(\vartheta);
   \end{aligned}

here :math:`a_1, a_2, \dots, a_m, \dots, d_1, d_2, \dots, d_m` denote rational numerical coefficients and :math:`\varphi(\vartheta), \psi(\vartheta), \chi(\vartheta), \varrho(\vartheta)` the corresponding integral rational functions of degree :math:`(m - 1)` in :math:`\vartheta`.

On account of (1) we have

.. math::

   1 + \{\varphi(\vartheta)\}^2 + \{\psi(\vartheta)\}^2 + \{\chi(\vartheta)\}^2 + \{\varrho(\vartheta)\}^2 = 0,

and in view of the irreducibility of the equation :math:`f(x) = 0`, the expression

.. math::

   F(x) = 1 + \{\varphi(x)\}^2 + \{\psi(x)\}^2 + \{\chi(x)\}^2 + \{\varrho(x)\}^2

therefore necessarily represents an integral rational function of :math:`x` that is divisible by :math:`f(x)`. Clearly :math:`F(x)` is a definite function of degree :math:`(2m - 2)` or lower, and consequently the quotient :math:`\frac{F(x)}{f(x)}` becomes a definite function of degree :math:`(m - 2)` or lower in :math:`x` with rational coefficients. In consequence, in view of our inductive hypothesis, :math:`\frac{F(x)}{f(x)}` can be represented as the quotient of two sums of squares of the kind specified in Theorem 43; and since :math:`F(x)` is itself such a sum of squares, it follows that :math:`f(x)` must likewise be a quotient of two sums of squares of the kind specified in Theorem 43. The proof of Theorem 43 is thereby completely established.

It would likely be very difficult to formulate and prove the corresponding facts for integral rational functions of two or more variables; yet let it be pointed out here that the representability of an arbitrary definite integral rational function of two variables as a quotient of sums of squares of integral functions has been proved by me in an entirely different way—under the assumption that not merely rational, but arbitrary real coefficients are admitted for the representing functions. [#fn_en_s38_3]_

.. [#fn_en_s38_1] “Ueber die Theorie der relativquadratischen Zahlkörper”, *Jahresber. d. Deutschen Math.-Vereinigung* Bd. 6, 1899 and *Math. Ann.* Bd. 51; further: “Ueber die Theorie der relativ-Abelschen Zahlkörper”, *Nachr. d. K. Ges. d. Wiss. zu Göttingen* 1898.

.. [#fn_en_s38_2] *Editorial note:* On p. 83 (folio ``0089``) of the 1899 Teubner *editio princeps*, the printer erroneously set the third term of this display equation with a second :math:`\xi` as :math:`\alpha\xi^2 + \beta\eta^2 + \gamma\xi^2 = 0`, whereas the prose two lines below correctly names the three unknowns :math:`\xi, \eta, \zeta`. We emit the mathematically intended :math:`\gamma\zeta^2` here.

.. [#fn_en_s38_3] “Ueber ternäre definite Formen”, *Acta Mathematica* Bd. 17.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
