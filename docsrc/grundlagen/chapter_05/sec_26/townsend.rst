:layout: book
:type: translation
:language: en
:canonical_id: § 26 (Townsend 1902)
:breadcrumb_title: § 26 (1902)
:order: 26
:folios: 0065, 0066, 0067, 0068, 0069
:page: 59–63
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s26:

§ 26: The Associative Law of Multiplication and the Two Distributive Laws for the New Algebra of Segments
=========================================================================================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

The associative law of multiplication

.. math::

   a(bc)=(ab)c

has also a place in our new algebra of segments.

Let there be given upon the first of the two fixed straight lines through :g:`O <0065.g1:O>` the segments

.. math::

   1 = OA, \quad b = OC, \quad c=OA'

and upon the second of these straight lines, the segments

.. math::

   a=OG,\quad b=OB.

In order to construct the segments

.. math::

   \begin{aligned}
   bc &= OB',\ \text{and} \quad \ bc=OC', \\
   ab &= OD, \\
   (ab) c &= OD',
   \end{aligned}

in accordance with § 24, draw :g:`A'B' <0065.g1:/ A1 B1 />` parallel to :g:`AB <0065.g1:/ A B />`, :g:`B'C' <0065.g1:/ B1 C1 />` parallel to :g:`BC <0065.g1:/ B C />`, :g:`CD <0065.g1:/ C D />` parallel to :g:`AG <0065.g1:/ A G />`, and :g:`A'D' <0065.g1:/ A1 D1 />` parallel to :g:`AD <0065.g1:/ A D />`. We see at once that the given law amounts to the same as saying that :g:`CD <0065.g1:/ C D />` must also be parallel to :g:`C'D' <0065.g1:/ C1 D1 />`.

.. picture:: 0065.g1.svg
   :alt: Fig. 43 — Proof of the associative law of multiplication a(bc) = (ab)c
   :caption: **Fig. 43** (1899 Teubner). :math:`a(bc) = (ab)c`.

Denote the point of intersection of the straight lines :g:`A'D' <0065.g1:/ A1 D1 />` and :g:`B'C' <0065.g1:/ B1 C1 />` by :g:`F' <0065.g1:F1>` and that of the straight lines :g:`AD <0065.g1:/ A D />` and :g:`BC <0065.g1:/ B C />` by :g:`F <0065.g1:F>`. Then the triangles :g:`ABF <0065.g1:< A B F >>` and :g:`A'B' F' <0065.g1:< A1 B1 F1 >>` have their homologous sides parallel to each other, and, according to Desargues's theorem, the three points :g:`O <0065.g1:O>`, :g:`F <0065.g1:F>`, :g:`F' <0065.g1:F1>` must lie in a straight line. Because of these conditions, we can apply the second part of Desargues's theorem to the two triangle :g:`CDF <0065.g1:< C D F >>` and :g:`C' D'F' <0065.g1:< C1 D1 F1 >>`, and hence show that, in fact, :g:`CD <0065.g1:/ C D />` is parallel to :g:`C'D' <0065.g1:/ C1 D1 />`.

Finally, upon the basis of Desargues's theorem, we shall show that the two distributive laws

.. math::

   a (b+c) = ab+ac

and

.. math::

   (a+b)c = ac+bc

hold for our algebra of segments.

In the proof of the first one of these laws, we shall make use of figure 46. [#fn1]_ In this figure, we have

.. math::

   \begin{array}{c}
   b = OA', c=OC', \\
   ab=OB', ab=OA'', ac=OC'', etc.
   \end{array}

In the same figure, :g:`B'' D_2 <0067.g1:/ B2 D2 />` is parallel to :g:`C''D_1 <0067.g1:/ C2 D1 />` which is parallel to the fixed straight line :g:`OA' <0067.g1:[ O A1 ]>`, and :g:`B'D_1 <0067.g1:/ B1 D1 />` is parallel to :g:`C'D_2 <0067.g1:/ C1 D2 />`, which is parallel to the fixed straight line :g:`OA'' <0067.g1:[ O A2 ]>`. Moreover, we have :g:`A' A'' <0067.g1:/ A1 A2 />` parallel to :g:`C'C'' <0067.g1:/ C1 C2 />`, and :g:`A'B'' <0067.g1:/ A1 B2 />` parallel to :g:`B' A'' <0067.g1:/ B1 A2 />`, parallel to :g:`F'D_2 <0067.g1:/ F1 D2 />`, parallel to :g:`F''D_1 <0067.g1:/ F2 D1 />`.

Our proposition amounts to asserting that we must necessarily have also

:math:`F'F''` parallel to :math:`A'A''` and to :math:`C'C''`.

We construct the following auxiliary lines:

| :g:`F''J <0067.g1:/ F2 J />` parallel to the fixed straight line :g:`OA' <0067.g1:[ O A1 ]>`,
| :g:`F'J <0067.g1:/ F1 J />` parallel to the fixed straight line :g:`OA'' <0067.g1:[ O A2 ]>`.

Let us denote the points of intersection of the straight lines :g:`C''D_1 <0067.g1:/ C2 D1 />` and :g:`C'D_2 <0067.g1:/ C1 D2 />`, :g:`C''D_1 <0067.g1:/ C2 D1 />` and :g:`F'J <0067.g1:/ F1 J />`, :g:`C'D_2 <0067.g1:/ C1 D2 />` and :g:`F''J <0067.g1:/ F2 J />` by :g:`G <0067.g1:G>`, :g:`H_1 <0067.g1:H1>`, :g:`H_2 <0067.g1:H2>`, respectively. Finally, we obtain the other auxiliary lines indicated in the figure by joining the points already constructed.

In the two triangles :math:`A' B'' C''` and :g:`F'D_2G`, the straight lines joining homologous vertices are parallel to each other. According to the second part of Desargues's theorem, it follows, therefore, that

:math:`A'C''` is parallel to :math:`F' G`.

.. picture:: 0067.g1.svg
   :alt: Fig. 44 — Proof of the left distributive law a(b + c) = ab + ac
   :caption: **Fig. 44** (1899 Teubner). :math:`a(b + c) = ab + ac`.

In the two triangles :g:`A'C''F''` and :g:`F'GH_2`, the straight lines joining the homologous vertices are also parallel to each other. From the properties already demonstrated, it follows by virtue of the second part of Desargues's theorem that we must have

:math:`A'F''` parallel to :math:`F'H_2`.

Since in the two horizontally shaded triangles :g:`OA'F'` and :g:`JH_2F' <0067.g1:< J H2 F1 >>` the homologous sides are parallel, Desargues's theorem shows that the three straight lines joining the homologous vertices, viz.:

.. math::

   OJ,\ A'H_2,\ F''F'

all intersect in one and the same point, say in :g:`P`.

In the same way, we have necessarily

.. math::

   A''F' \; \text{parallel to} \; F''H_1

and since, in the two obliquely shaded triangles :g:`OA''F' <0067.g1:< O A2 F1 >>` and :g:`JH_1F'' <0067.g1:< J H1 F2 >>`, the homologous sides are parallel, then, in consequence of Desargues's theorem, the three straight lines joining the homologous vertices, viz.:

.. math::

   OJ, A''H_1, F'F''

all intersect likewise in the same point, namely, in point :g:`P`.

Moreover, in the triangles :g:`OA'A''` and :g:`JH_2H_1`, the straight lines joining the homologous vertices all pass through this same point :g:`P`, and, consequently, it follows that we have

.. math::

   H_1H_2 \; \text{parallel to} \; A'A'',

and, therefore,

.. math::

   H_1H_2 \; \text{parallel to} \; C'C'',

Finally, let us consider the figure :math:`F''H_2C'C''H_1F'F''`. Since, in this figure, we have

.. math::

   \begin{aligned}
   F''H_2 \; \text{parallel to} \; &\; C'F', \; \text{parallel to} \; C''H_1, \\
   GH_2C' \quad \text{" "}\quad &\; F''C'', \; \text{" "}\quad H_1F', \\
   C'C'' \quad \text{" "}\quad &\; H_1H_2, \;
   \end{aligned}

we recognize here again figure 43, which we have already made use of in § 25 to prove the commutative law of addition. The conclusions, analogous to those which we reached there, show that we must have

.. math::

   F'F'' \; \text{parallel to} \; H_1H_2

and, consequently, we must have also

.. math::

   F'F'' \; \text{parallel to} \; A'A'',

which result concludes our demonstration.

To prove the second formula of the distributive law, we make use of an entirely different figure,–figure 47. In this figure, we have

.. math::

   1 = OD,\ a = OA,\ a = OB,\ b = OG,\ c = OD',

.. math::

   ac = OA',\ ac = OB',\ BC = OG', \; \text{etc.} ,

and, furthermore, we have

| :g:`GH <0069.g1:/ G H />` parallel to :g:`G'H' <0069.g1:/ G1 H1 />`, parallel to the fixed line :g:`OA <0069.g1:[ O A ]>`,
| :g:`GH <0069.g1:/ G H />` parallel to :g:`A'H' <0069.g1:/ A1 H1 />`, parallel to the fixed line :g:`OB <0069.g1:[ O B ]>`,

We have also

.. math::

   \begin{aligned}
   AB &\; \text{parallel to} \; A'B' \\
   BD &\; \text{" "} \; B'D' \\
   DG &\; \text{" "} \; D'G' \\
   HJ &\; \text{" "} \; H'J'.
   \end{aligned}

That which we are to prove amounts, then, to demonstrating that

.. math::

   DJ \; \text{must be parallel to} \; D'J'.

Denote the points in which :g:`BD <0069.g1:/ B D />` and :g:`GD <0069.g1:/ G D />` intersect the straight line :g:`AH <0069.g1:/ A H />` by :g:`C <0069.g1:C>` and :g:`F <0069.g1:F>`, respectively, and the points in which :g:`B'D' <0069.g1:/ B1 D1 />` and :g:`G'D' <0069.g1:/ G1 D1 />` intersect the straight line :g:`A'H' <0069.g1:/ A1 H1 />` by :g:`C' <0069.g1:C1>` and :g:`F' <0069.g1:F1>`, respectively. Finally, draw the auxiliary lines :g:`FJ <0069.g1:/ F J />` and :g:`F'J' <0069.g1:/ F1 J1 />`, indicated in the figure by dotted lines.

.. picture:: 0069.g1.svg
   :alt: Fig. 45 — Proof of the right distributive law (a + b)c = ac + bc
   :caption: **Fig. 45** (1899 Teubner). :math:`(a + b)c = ac + bc`.

In the triangles :g:`ABC` and :g:`A'B'C'`, the homologous sides are parallel and, consequently, by Desargues's theorem the three points :g:`O <0069.g1:O>`, :g:`C <0069.g1:C>`, :g:`C' <0069.g1:C1>` lie on a straight line. Then, by considering in the same way the triangles :g:`CDF <0065.g1:< C D F >>` and :g:`CD'F'`, it follows that the points :g:`O <0069.g1:O>`, :g:`F <0069.g1:F>`, :g:`F' <0069.g1:F1>` lie upon the same straight line and likewise, from a consideration of the triangles :g:`FGH` and :g:`F'G'H'`, we find the points :g:`O <0069.g1:O>`, :g:`H <0069.g1:H>`, :g:`H' <0069.g1:H1>` to be situated on a straight line. Now, in the triangles :g:`FHJ` and :g:`F'H'J'`, the straight lines joining the homologous vertices all pass through the same point :g:`O <0069.g1:O>`, and, hence, as a consequence of the second part of Desargues's theorem, the straight lines :g:`FJ <0069.g1:/ F J />` and :g:`F'J' <0069.g1:/ F1 J1 />` must also be parallel to each other. Finally, a consideration of the triangles :g:`DFJ <0069.g1:< D F J >>` and :g:`D'F'J' <0069.g1:< D1 F1 J1 >>` shows that the straight lines :g:`DJ <0069.g1:/ D J />` and :g:`D'J' <0069.g1:/ D1 J1 />` are parallel to each other and with this our proof is completed.

.. [#fn1] Figures 46, 47, and 48 were designed by :person:`Dr. Von Schaper <schaper>`, as have also the details of the demonstrations relating to these figures.

.. toctree::
   :hidden:

   de
   summary
   notes
