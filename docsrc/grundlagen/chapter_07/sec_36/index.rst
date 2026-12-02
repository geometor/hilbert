:layout: book
:canonical_id: § 36
:breadcrumb_title: § 36
:order: 36
:folios: 0084, 0085, 0086
:page: 78–80
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves Theorem 40, showing that every geometric construction solvable on the basis of Axioms I to V alone can be carried out using only a straightedge and a segment-transporter by reducing parallels, perpendiculars, and angle transfer to line drawing and segment laying-off.
:card_image: 0085.g1.svg
:media_style: vector

.. _grundlagen-en-s36:

§ 36. Geometrical Constructions Using Straightedge and Segment-Transporter
==========================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Let a spatial geometry be given in which all of Axioms I–V hold; for the sake of simplicity, we consider in this chapter a planar geometry contained within this spatial geometry and investigate the question of which elementary problems of construction are necessarily executable in such a geometry.

On the basis of Axioms I, the execution of the following task is always possible:

**Problem 1.** To join two points by a straight line and to find the point of intersection of two straight lines, provided the lines are not parallel.

Axiom III makes possible the execution of the following task:

**Problem 2.** Through a given point to draw a parallel to a given straight line.

On the basis of the :term:`congruence axioms <congruenz>` IV, the laying-off of segments and angles is possible; that is, the following tasks can be solved in the given geometry:

**Problem 3.** To lay off a given segment upon a given straight line starting from a given point.

**Problem 4.** To lay off a given angle upon a given straight line, or to construct a straight line that cuts a given straight line at a given angle.

No new tasks become solvable on the basis of the axioms of Groups II and V; we thus see that, under the exclusive use of Axioms I–V, all and only those problems of construction are solvable which can be reduced to the Problems 1–4 just stated.

To the fundamental Problems 1–4 we further add the following:

**Problem 5.** To draw a perpendicular to a given straight line.

We recognize immediately that this Problem 5 can be solved in various ways by means of Problems 1–4.

To execute Problem 1 we require the *straightedge*. An instrument that serves to execute Problem 3—that is, makes possible the laying-off of a segment upon a given straight line—we call a :term:`segment-transporter <streckenuebertrager>` (*Streckenübertrager*). We will now show that Problems 2, 4, and 5 can be reduced to the solution of Problems 1 and 3, and hence that all of Problems 1–5 are solvable solely by means of straightedge and segment-transporter. We thus arrive at the following result:

.. _grundlagen-en-thm-40:

**Theorem 40.** *Those problems of geometrical construction that are solvable under the exclusive use of Axioms* I–V *can necessarily be carried out by means of straightedge and segment-transporter.*

**Proof.** To reduce Problem 2 to Problems 1 and 3, we join the given point :g:`P <0085.g1:P>` with any point :g:`A <0085.g1:A>` of the given straight line :g:`AB <0085.g1:[ A B ]>` and produce :g:`PA <0085.g1:/ P A />` beyond :g:`A <0085.g1:A>` by its own length to :g:`C <0085.g1:C>` (so that :g:`AC <0085.g1:/ A C />` equals :g:`PA <0085.g1:/ P A />`). Next we join :g:`C <0085.g1:C>` with any other point :g:`B <0085.g1:B>` of the given straight line and produce :g:`CB <0085.g1:/ B C />` beyond :g:`B <0085.g1:B>` by its own length to :g:`Q <0085.g1:Q>` (making :g:`BQ <0085.g1:/ Q B />` equal to :g:`CB <0085.g1:/ B C />`); the straight line :g:`PQ <0085.g1:[ P Q ]>` is the required parallel.

.. picture:: 0085.g1.svg
   :alt: Fig. 48 — Constructing the parallel PQ through P to line AB using straightedge and segment-transporter by doubling PA to C and CB to Q
   :caption: **Fig. 48.** Parallel construction (Problem 2): doubling :g:`PA <0085.g1:/ P A />` to :g:`AC <0085.g1:/ A C />` and :g:`CB <0085.g1:/ B C />` to :g:`BQ <0085.g1:/ Q B />` yields :g:`PQ <0085.g1:[ P Q ]>` parallel to :g:`AB <0085.g1:[ A B ]>`.

We solve Problem 5 in the following manner. Let :g:`A <0085.g2:A>` be an arbitrary point of the given straight line :g:`BC <0085.g2:[ B C ]>`; from :g:`A <0085.g2:A>` we then lay off along this line to both sides two equal segments :g:`AB <0085.g2:/ A B />` and :g:`AC <0085.g2:/ A C />`, and determine upon any two other straight lines passing through :g:`A <0085.g2:A>` the points :g:`E <0085.g2:E>` and :g:`D <0085.g2:D>` so that the segments :g:`AD <0085.g2:/ A D />` and :g:`AE <0085.g2:/ A E />` also become equal to the segments :g:`AB <0085.g2:/ A B />` and :g:`AC <0085.g2:/ A C />`.

.. picture:: 0085.g2.svg
   :alt: Fig. 49 — Constructing perpendicular FH to line BC using straightedge and segment-transporter via four equal radii AB = AC = AD = AE and orthocenter H of triangle BCF
   :caption: **Fig. 49.** Perpendicular construction (Problem 5): equal radii :g:`AB <0085.g2:/ A B />`, :g:`AC <0085.g2:/ A C />`, :g:`AD <0085.g2:/ A D />`, :g:`AE <0085.g2:/ A E />` determine orthocenter :g:`H <0085.g2:H>` of :g:`△BCF <0085.g2:< B C F >>`, yielding :g:`FH <0085.g2:[ F H ]>` perpendicular to :g:`BC <0085.g2:[ B C ]>`.

Let the straight lines :g:`BD <0085.g2:/ B D />` and :g:`CE <0085.g2:/ C E />` intersect in :g:`F <0085.g2:F>`, and the straight lines :g:`BE <0085.g2:/ B E />` and :g:`CD <0085.g2:/ C D />` in :g:`H <0085.g2:H>`: then :g:`FH <0085.g2:[ F H ]>` is the required perpendicular. Indeed, the angles :g:`∠BDC <0085.g2:< B D C >>` and :g:`∠BEC <0085.g2:< B E C >>` are right angles as :ref:`angles in a semicircle <euclid:iii.31>` over :g:`BC <0085.g2:/ B C />`, and therefore, by the theorem on the orthocenter of a triangle applied to the triangle :g:`BCF <0085.g2:< B C F >>`, the line :g:`FH <0085.g2:[ F H ]>` is likewise perpendicular to :g:`BC <0085.g2:[ B C ]>`.

We can now easily solve Problem 4 as well solely by drawing straight lines and laying off segments; for instance, we adopt the following procedure, which requires only drawing parallels and dropping perpendiculars. Let :g:`β <0086.g1:< D A B )>` be the angle to be laid off and :g:`A <0086.g1:A>` the vertex of this angle. We draw the straight line :g:`l <0086.g1:[ A C ]>` through :g:`A <0086.g1:A>` parallel to the given straight line upon which the given angle :g:`β <0086.g1:< D A B )>` is to be laid off. From an arbitrary point :g:`B <0086.g1:B>` on one side :g:`AB <0086.g1:[ A B ]>` of :g:`β <0086.g1:< D A B )>`, we drop perpendiculars :g:`BD <0086.g1:/ B D />` and :g:`BC <0086.g1:/ B C />` onto the other side :g:`AD <0086.g1:[ A D ]>` of the angle :g:`β <0086.g1:< D A B )>` and onto :g:`l <0086.g1:[ A C ]>`. Let the feet of these perpendiculars be :g:`D <0086.g1:D>` and :g:`C <0086.g1:C>`. Dropping perpendiculars is effected by means of Problems 2 and 5. Then from :g:`A <0086.g1:A>` we drop a perpendicular :g:`AE <0086.g1:/ A E />` onto :g:`CD <0086.g1:/ C D />`, and let its foot be :g:`E <0086.g1:E>`.

.. picture:: 0086.g1.svg
   :alt: Fig. 50 — Transferring angle β with vertex A onto line l (AC) using only parallels and perpendiculars BD ⊥ AD, BC ⊥ AC, and AE ⊥ CD
   :caption: **Fig. 50.** Angle transfer (Problem 4): perpendiculars :g:`BD <0086.g1:/ B D />`, :g:`BC <0086.g1:/ B C />`, and :g:`AE <0086.g1:/ A E />` on segment :g:`AB <0086.g1:/ A B />` (labeled :math:`c`) produce :g:`∠CAE <0086.g1:< C A E )>` equal to :g:`β <0086.g1:< D A B )>`.

By the proof carried out in § 14, :g:`∠CAE <0086.g1:< C A E )>` :math:`=` :g:`β <0086.g1:< D A B )>`; Problem 4 is thus likewise reduced to Problems 1 and 3, and Theorem 40 is thereby completely proved.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
