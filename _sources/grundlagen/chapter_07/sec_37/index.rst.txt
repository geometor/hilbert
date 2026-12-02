:layout: book
:canonical_id: § 37
:breadcrumb_title: § 37
:order: 37
:folios: 0086, 0087, 0088
:page: 80–82
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Proves Theorem 41, characterizing straightedge-and-segment-transporter constructible points as those whose coordinates arise from given coordinates by rational operations and square roots of sums of two squares, and proves via a right-triangle counterexample that this class is strictly narrower than compass constructions.
:card_image: ../sec_36/0085.g2.svg
:media_style: vector

.. _grundlagen-en-s37:

§ 37. Analytic Representation of the Coordinates of Constructible Points
========================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Besides the elementary geometric problems treated in § 36, there exists a wide range of further problems whose solution requires only the drawing of straight lines and the laying-off of segments. In order to survey the domain of all problems solvable in this way, we base our further inquiry upon a rectangular coordinate system and conceive the coordinates of points in the usual manner as real numbers or as functions of certain arbitrary parameters. To answer the question concerning the totality of all constructible points, we proceed as follows:

Let a system of definite points be given; from the coordinates of these points we assemble a domain :math:`R`, which contains certain real numbers and certain arbitrary parameters :math:`p`. Next we consider the totality of all those points constructible from the given system of points by drawing straight lines and laying off segments. Let the domain formed by the coordinates of these points be called :math:`\Omega(R)`; it contains certain real numbers and functions of the arbitrary parameters :math:`p`.

Our investigations in § 17 show that drawing straight lines and parallels amounts analytically to applying addition, multiplication, subtraction, and division of segments; furthermore, the familiar rotation formula established in § 9 teaches that laying off segments along an arbitrary straight line requires no other analytic operation than extracting the square root of a sum of two squares whose bases have already been constructed. Conversely, in consequence of the :ref:`Pythagorean theorem <euclid:i.47>`, one can always construct by means of a right-angled triangle the square root of the sum of the squares of two segments merely by laying off segments.

From these considerations it follows that the domain :math:`\Omega(R)` contains all and only those real numbers and functions of the parameters :math:`p` that arise from the numbers and parameters in :math:`R` through a finite number of applications of five operations of calculation—namely, the four elementary arithmetic operations together with the extraction of the square root of a sum of two squares admitted as a fifth operation. We state this result as follows:

.. _grundlagen-en-thm-41:

**Theorem 41.** A problem of geometrical construction is solvable by drawing straight lines and laying off segments—that is, by means of straightedge and :term:`segment-transporter <streckenuebertrager>`—if and only if, in the analytic treatment of the problem, the coordinates of the sought points are functions of the coordinates of the given points whose formation requires only rational operations and the operation of extracting the square root of the sum of two squares.

From this theorem we can recognize at once that not every problem solvable by means of a compass can also be solved solely by means of straightedge and segment-transporter. To that end we take as our basis the geometry erected in § 9 with the help of the algebraic number domain :math:`\Omega`; in this geometry there exist only such segments as are constructible by means of straightedge and segment-transporter, namely the segments determined by numbers of the domain :math:`\Omega`.

Now if :math:`\omega` is any number in :math:`\Omega`, we readily perceive from the definition of the domain :math:`\Omega` that every algebraic number conjugate to :math:`\omega` must also lie in :math:`\Omega`; and since the numbers of the domain :math:`\Omega` are clearly all real, it follows that the domain :math:`\Omega` can contain only such real algebraic numbers whose conjugates are likewise real.

We now pose the problem of constructing a right-angled triangle with hypotenuse :math:`1` and one leg :math:`|\sqrt{2}| - 1`. Now the algebraic number :math:`\sqrt{2|\sqrt{2}| - 2}`, which expresses the numerical value of the other leg, does not occur in the number domain :math:`\Omega`, because the number :math:`\sqrt{-2|\sqrt{2}| - 2}` conjugate to it turns out to be imaginary. The problem posed is therefore not solvable in the geometry taken as our basis, and hence cannot be solvable at all by means of straightedge and segment-transporter, although the construction by means of the compass is immediately executable.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
