:layout: book
:canonical_id: § 26
:breadcrumb_title: § 26
:order: 26
:folios: 0065, 0066, 0067, 0068, 0069
:page: 59–63
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves the associative law of multiplication a(bc) = (ab)c and both the left and right distributive laws a(b + c) = ab + ac and (a + b)c = ac + bc in the Desarguesian segment calculus using Figures 43–45, with Dr. von Schaper's distributive-law proofs.
:card_image: 0065.g1.svg
:media_style: vector

.. _grundlagen-en-s26:

§ 26. The Associative Law of Multiplication and the Two Distributive Laws in the New Segment Calculus
=====================================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Under our assumptions, the *associative* law also holds for the multiplication of segments:

.. math::

   a(bc) = (ab)c.

Let the segments

.. math::

   1 = OA, \quad b = OC, \quad c = OA'

be given on the first of the two fixed straight lines through :g:`O <0065.g1:O>`, and the segments

.. math::

   a = OG \quad \text{and} \quad b = OB

on the other straight line. In order to construct in turn, according to the prescription of § 24, the segments

.. math::

   \begin{aligned}
   bc &= OB' \quad \text{and} \quad bc = OC', \\
   ab &= OD, \\
   (ab)c &= OD',
   \end{aligned}

we draw :g:`A′B′ <0065.g1:/ A1 B1 />` parallel to :g:`AB <0065.g1:/ A B />`, :g:`B′C′ <0065.g1:/ B1 C1 />` parallel to :g:`BC <0065.g1:/ B C />`, :g:`CD <0065.g1:/ C D />` parallel to :g:`AG <0065.g1:/ A G />`, as well as :g:`A′D′ <0065.g1:/ A1 D1 />` parallel to :g:`AD <0065.g1:/ A D />`; as we immediately recognize, our assertion then amounts to saying that :g:`CD <0065.g1:/ C D />` must also be parallel to :g:`C′D′ <0065.g1:/ C1 D1 />`.

.. picture:: 0065.g1.svg
   :alt: Fig. 43 — Desarguesian proof of associative multiplication a(bc) = (ab)c with triangles ABF, A′B′F′ and CDF, C′D′F′ aligned along perspective ray OFF′
   :caption: **Fig. 43.** :math:`a(bc) = (ab)c`. Triangles :g:`ABF <0065.g1:< A B F >>` and :g:`A′B′F′ <0065.g1:< A1 B1 F1 >>` place :g:`O, F, F′ <0065.g1:[ O F ]>` on one line, whence triangles :g:`CDF <0065.g1:< C D F >>` and :g:`C′D′F′ <0065.g1:< C1 D1 F1 >>` yield :g:`CD <0065.g1:/ C D />` :math:`\parallel` :g:`C′D′ <0065.g1:/ C1 D1 />`.

If we now denote the intersection point of the straight lines :g:`AD <0065.g1:/ A D />` and :g:`BC <0065.g1:/ B C />` by :g:`F <0065.g1:F>` and the intersection point of the straight lines :g:`A′D′ <0065.g1:/ A1 D1 />` and :g:`B′C′ <0065.g1:/ B1 C1 />` by :g:`F′ <0065.g1:F1>`, then in the triangles :g:`ABF <0065.g1:< A B F >>` and :g:`A′B′F′ <0065.g1:< A1 B1 F1 >>` the corresponding sides are parallel to one another; by :term:`Desargues's theorem <desarguesscher-satz>`, the three points :g:`O <0065.g1:O>`, :g:`F <0065.g1:F>`, :g:`F′ <0065.g1:F1>` therefore lie on a :g:`straight line <0065.g1:[ O F ]>`. On account of this circumstance, we can apply the second statement of Desargues's theorem to the two triangles :g:`CDF <0065.g1:< C D F >>` and :g:`C′D′F′ <0065.g1:< C1 D1 F1 >>`, and recognize from this that :g:`CD <0065.g1:/ C D />` is indeed parallel to :g:`C′D′ <0065.g1:/ C1 D1 />`.

Finally, we prove in our :term:`segment calculus <streckenrechnung>` on the basis of Desargues's theorem the two distributive laws:

.. math::

   a(b + c) = ab + ac \quad \text{and} \quad (a + b)c = ac + bc.

For the proof of the *first* law, Figure 44 [#fn_en_s26_1]_ serves. In it we have

.. math::

   b = OA', \quad c = OC', \quad ab = OB', \quad ab = OA'', \quad ac = OC'', \quad \text{and so forth,}

and

| :g:`B″D_2 <0067.g1:/ B2 D2 />` parallel to :g:`C″D_1 <0067.g1:/ C2 D1 />` parallel to the fixed straight line :g:`OA′ <0067.g1:[ O A1 ]>`,
| :g:`B′D_1 <0067.g1:/ B1 D1 />` parallel to :g:`C′D_2 <0067.g1:/ C1 D2 />` parallel to the fixed straight line :g:`OA″ <0067.g1:[ O A2 ]>`;

furthermore, :g:`A′A″ <0067.g1:/ A1 A2 />` is parallel to :g:`C′C″ <0067.g1:/ C1 C2 />`, and

| :g:`A′B″ <0067.g1:/ A1 B2 />` parallel to :g:`B′A″ <0067.g1:/ B1 A2 />` parallel to :g:`F′D_2 <0067.g1:/ F1 D2 />` parallel to :g:`F″D_1 <0067.g1:/ F2 D1 />`.

The assertion amounts to saying that then also

.. math::

   F'F'' \;\text{parallel to}\; A'A'' \quad \text{and} \quad C'C''

must hold.

We construct the following auxiliary lines:

| :g:`F″J <0067.g1:/ F2 J />` parallel to the fixed straight line :g:`OA′ <0067.g1:[ O A1 ]>`,
| :g:`F′J <0067.g1:/ F1 J />` parallel to the fixed straight line :g:`OA″ <0067.g1:[ O A2 ]>`;

let the intersection points of the straight lines :g:`C″D_1 <0067.g1:/ C2 D1 />` and :g:`C′D_2 <0067.g1:/ C1 D2 />`, :g:`C″D_1 <0067.g1:/ C2 D1 />` and :g:`F′J <0067.g1:/ F1 J />`, :g:`C′D_2 <0067.g1:/ C1 D2 />` and :g:`F″J <0067.g1:/ F2 J />` be called :g:`G <0067.g1:G>`, :g:`H_1 <0067.g1:H1>`, :g:`H_2 <0067.g1:H2>`; finally, we obtain the further auxiliary lines drawn dotted in Figure 44 by joining points already constructed.

In the two triangles :math:`A'B''C''` and :math:`F'D_2G`, the straight lines joining corresponding vertices run parallel to one another; by the second statement of Desargues's theorem it therefore follows that

.. math::

   A'C'' \;\text{is parallel to}\; F'G.

.. picture:: 0067.g1.svg
   :alt: Fig. 44 — Hans von Schaper's proof of the left distributive law a(b + c) = ab + ac with horizontally hatched triangles OA′F″, JH₂F′ and diagonally hatched triangles OA″F′, JH₁F″
   :caption: **Fig. 44.** :math:`a(b + c) = ab + ac`. Horizontally hatched triangles :g:`OA′F″ <0067.g1:< O A1 F2 >>`, :g:`JH_2F′ <0067.g1:< J H2 F1 >>` and diagonally hatched triangles :g:`OA″F′ <0067.g1:< O A2 F1 >>`, :g:`JH_1F″ <0067.g1:< J H1 F2 >>` yield :g:`F′F″ <0067.g1:/ F1 F2 />` :math:`\parallel` :g:`A′A″ <0067.g1:/ A1 A2 />`.

In the two triangles :math:`A'C''F''` and :math:`F'GH_2`, the straight lines joining corresponding vertices likewise run parallel to one another; on account of the fact just found, it follows by the second statement of Desargues's theorem that

.. math::

   A'F'' \;\text{is parallel to}\; F'H_2.

Since thus in the two horizontally hatched triangles :g:`OA′F″ <0067.g1:< O A1 F2 >>` and :g:`JH_2F′ <0067.g1:< J H2 F1 >>` the corresponding sides are parallel, Desargues's theorem teaches that the three joining straight lines

.. math::

   OJ, \quad A'H_2, \quad F''F'

meet in one and the same point, say at :math:`P`.

In the same way we find that also

.. math::

   A''F' \;\text{is parallel to}\; F''H_1,

and since thus in the two diagonally hatched triangles :g:`OA″F′ <0067.g1:< O A2 F1 >>` and :g:`JH_1F″ <0067.g1:< J H1 F2 >>` the corresponding sides run parallel, according to Desargues's theorem the three joining straight lines

.. math::

   OJ, \quad A''H_1, \quad F'F''

likewise meet in a single point—the point :math:`P`.

Now, for the triangles :math:`OA'A''` and :math:`JH_2H_1`, the straight lines joining corresponding vertices pass through the same point :math:`P`, and consequently it follows that

.. math::

   H_1H_2 \;\text{is parallel to}\; A'A'';

consequently also

.. math::

   H_1H_2 \;\text{is parallel to}\; C'C''.

Finally, we consider the figure :math:`F''H_2C'C''H_1F'F''`. Since in this figure

.. math::

   \begin{aligned}
   F''H_2 &\parallel C'F' \parallel C''H_1, \\
   H_2C' &\parallel F''C'' \parallel H_1F', \\
   C'C'' &\parallel H_1H_2,
   \end{aligned}

we recognize here again Figure 41, which we used in § 25 to prove the commutative law of addition. The corresponding deductions as there then show that

.. math::

   F'F'' \;\text{is parallel to}\; H_1H_2,

and since consequently :g:`F′F″ <0067.g1:/ F1 F2 />` is also parallel to :g:`A′A″ <0067.g1:/ A1 A2 />`, the proof of our assertion is completely accomplished.

For the proof of the *second* formula of the distributive law, the wholly different Figure 45 serves. In it we have

.. math::

   \begin{aligned}
   1 &= OD, \quad a = OA, \quad a = OB, \quad b = OG, \quad c = OD', \\
   ac &= OA', \quad ac = OB', \quad bc = OG', \quad \text{and so forth,}
   \end{aligned}

and

| :g:`GH <0069.g1:/ G H />` parallel to :g:`G′H′ <0069.g1:/ G1 H1 />` parallel to the fixed straight line :g:`OA <0069.g1:[ O A ]>`,
| :g:`AH <0069.g1:/ A H />` parallel to :g:`A′H′ <0069.g1:/ A1 H1 />` parallel to the fixed straight line :g:`OB <0069.g1:[ O B ]>`,

and further

| :g:`AB <0069.g1:/ A B />` parallel to :g:`A′B′ <0069.g1:/ A1 B1 />`,
| :g:`BD <0069.g1:/ B D />` parallel to :g:`B′D′ <0069.g1:/ B1 D1 />`,
| :g:`DG <0069.g1:/ G D />` parallel to :g:`D′G′ <0069.g1:/ G1 D1 />`,
| :g:`HJ <0069.g1:/ H J />` parallel to :g:`H′J′ <0069.g1:/ H1 J1 />`.

The assertion amounts to saying that then also

.. math::

   DJ \;\text{must be parallel to}\; D'J'.

We denote the points in which :g:`BD <0069.g1:/ B D />` and :g:`GD <0069.g1:/ G D />` meet the straight line :g:`AH <0069.g1:/ A H />` by :g:`C <0069.g1:C>` and :g:`F <0069.g1:F>`, respectively, and further the points in which :g:`B′D′ <0069.g1:/ B1 D1 />` and :g:`G′D′ <0069.g1:/ G1 D1 />` meet the straight line :g:`A′H′ <0069.g1:/ A1 H1 />` by :g:`C′ <0069.g1:C1>` and :g:`F′ <0069.g1:F1>`, respectively; finally, we also draw the auxiliary lines :g:`FJ <0069.g1:/ F J />` and :g:`F′J′ <0069.g1:/ F1 J1 />` shown dotted in Figure 45.

.. picture:: 0069.g1.svg
   :alt: Fig. 45 — Hans von Schaper's homothetic proof of the right distributive law (a + b)c = ac + bc with outer primed configuration scaled by c from O and dashed auxiliary lines FJ ∥ F′J′
   :caption: **Fig. 45.** :math:`(a + b)c = ac + bc`. Perspective triangles from :g:`O <0069.g1:O>` yield :g:`FJ <0069.g1:/ F J />` :math:`\parallel` :g:`F′J′ <0069.g1:/ F1 J1 />` and then triangles :g:`DFJ <0069.g1:< D F J >>`, :g:`D′F′J′ <0069.g1:< D1 F1 J1 >>` yield :g:`DJ <0069.g1:/ D J />` :math:`\parallel` :g:`D′J′ <0069.g1:/ D1 J1 />`.

In the triangles :math:`ABC` and :math:`A'B'C'` the corresponding sides run parallel; consequently, by Desargues's theorem, the three points :g:`O <0069.g1:O>`, :g:`C <0069.g1:C>`, :g:`C′ <0069.g1:C1>` lie on a straight line. In the same way it then follows from considering the triangles :math:`CDF` and :math:`C'D'F'` that :g:`O <0069.g1:O>`, :g:`F <0069.g1:F>`, :g:`F′ <0069.g1:F1>` lie on a straight line, and considering the triangles :math:`FGH` and :math:`F'G'H'` teaches that :g:`O <0069.g1:O>`, :g:`H <0069.g1:H>`, :g:`H′ <0069.g1:H1>` are points of a straight line. Now in the triangles :math:`FHJ` and :math:`F'H'J'` the lines joining corresponding vertices pass through the same point :g:`O <0069.g1:O>`, and consequently by the second statement of Desargues's theorem the straight lines :g:`FJ <0069.g1:/ F J />` and :g:`F′J′ <0069.g1:/ F1 J1 />` are parallel to one another. Finally, consideration of the triangles :g:`DFJ <0069.g1:< D F J >>` and :g:`D′F′J′ <0069.g1:< D1 F1 J1 >>` shows that the straight lines :g:`DJ <0069.g1:/ D J />` and :g:`D′J′ <0069.g1:/ D1 J1 />` are parallel to one another, and with this the proof of our assertion is completely accomplished.

----

.. rubric:: Footnotes

.. [#fn_en_s26_1] Figures 44, 45, and 47 were designed by Dr. :person:`von Schaper <schaper>`, who also carried out the accompanying proofs.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
