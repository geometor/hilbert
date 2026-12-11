:layout: book
:type: translation
:language: en
:canonical_id: § 17 (Townsend 1902)
:breadcrumb_title: § 17 (1902)
:order: 17
:folios: 0043, 0044, 0045
:page: 37–39
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-townsend-s17:

§ 17: Equations of Straight Lines and of Planes
===============================================

.. rubric:: David Hilbert — *The Foundations of Geometry* (Authorized Translation by E. J. Townsend, 1902)

To the system of segments already discussed, let us now add a second system. We will distinguish the segments of the new system from those of the former one by means of a special sign, and will call them “*negative*” segments in contradistinction to the “*positive*” segments already considered. If we introduce also the segment :g:`O <0044.g1:O>`, which is determined by a single point, and make other appropriate conventions, then all of the rules deduced in § 13 for calculating with real numbers will hold equally well here for calculating with segments. We call special attention to the following particular propositions:

* We have always :math:`a\cdot 1 = 1\cdot a=a`.

* If :math:`a\cdot b=0`, then either :math:`a=0`, or :math:`b=0`.

* If :math:`a>b` and :math:`c>0`, then :math:`ac>bc`.

In a plane :math:`\alpha`, we now take two straight lines cutting each other in :g:`O <0044.g1:O>` at right angles as the fixed axes of rectangular co-ordinates, and lay off from :g:`O <0044.g1:O>` upon these two straight lines the arbitrary segments :g:`x <0044.g1:x>` and :g:`y <0044.g1:y>`. We lay off these segments upon the one side or upon the other side of :g:`O <0044.g1:O>`, according as they are positive or negative. At the extremities of :g:`x <0044.g1:x>` and :g:`y <0044.g1:y>`, erect perpendiculars and determine the point :g:`P <0044.g1:P>` of their intersection. The segments :g:`x <0044.g1:x>` and :g:`y <0044.g1:y>` are called the co-ordinates of :g:`P <0044.g1:P>`. Every point of the plane :math:`\alpha` is uniquely determined by its co-ordinates :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>`, which may be positive, negative, or zero.

.. picture:: 0044.g1.svg
   :alt: Fig. 27 — Rectangular coordinate axes OX and OY with lines l and l′
   :caption: **Fig. 27.**

Let :g:`l <0044.g1:l>` be a straight line in the plane :math:`\alpha`, such that it shall pass through :g:`O <0044.g1:O>` and also through a point :g:`C <0044.g1:C>` having the co-ordinates :g:`a <0044.g1:a>`, :g:`b <0044.g1:b>`. If :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` are the co-ordinates

of any point on :g:`l <0044.g1:l>`, it follows at once from theorem 22 that

.. math::

   a: b = x: y,

or

.. math::

   bx-ay = 0,

is the equation of the straight line :g:`l <0044.g1:l>`. If :g:`l' <0044.g1:l1>` is a straight line parallel to :g:`l <0044.g1:l>` and cutting off from the :g:`x <0044.g1:x>`-axis the segment :g:`c <0044.g1:c>`, then we may obtain the equation of the straight line :g:`l' <0044.g1:l1>` by replacing, in the equation for :g:`l <0044.g1:l>`, the segment :g:`x <0044.g1:x>` by the segment :math:`x-c`. The desired equation will then be of the form

.. math::

   bx-ay-bc=0.

From these considerations, we may easily conclude, independently of the axiom of Archimedes, that every straight line of a plane is represented by an equation which is linear in the co-ordinates :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>`, and, conversely, every such linear equation represents a straight line when the co-ordinates are segments appertaining to the geometry in question. The corresponding results for the geometry of space may be easily deduced.

The remaining parts of geometry may now be developed by the usual methods of analytic geometry.

So far in this chapter, we have made absolutely no use of the axiom of Archimedes. If now we assume the validity of this axiom, we can arrange a definite correspondence between the points on any straight line in space and the real numbers. This may be accomplished in the following manner.

We first select on a straight line any two points, and assign to these points the numbers :math:`0` and :math:`1`. Then, bisect the segment :math:`(0,1)` thus determined and denote the middle point by the number :math:`\frac{1}{2}`. In the same way, we denote the middle of :math:`(0, \frac{1}{2})` by :math:`\frac{1}{4}`, etc. After applying this process :math:`n` times, we obtain a point which corresponds to :math:`\frac{1}{2^n}`.  Now, lay off :math:`m` times in both directions from the point :g:`O <0044.g1:O>` the segment :math:`(O,\frac{1}{2^n})`. We obtain in this manner a point corresponding to the numbers :math:`\frac{m}{2^n})` and :math:`-\frac{m}{2^n})`. From the axiom of Archimedes, we now easily see that, upon the basis of this association, to each arbitrary point of a straight line there corresponds a single, definite, real number, and, indeed, such that this correspondence possesses the following property: If :g:`A`, :g:`B`, :g:`C <0044.g1:C>` are any three points on a straight line and :math:`\alpha`, :math:`\beta`, :math:`\gamma` are the corresponding real numbers, and, if :g:`B` lies between :g:`A` and :g:`C <0044.g1:C>`, then one of the inequalities,

.. math::

   \alpha<\beta<\gamma\ \text{or} \quad \ \alpha>\beta>\gamma,

is always fulfilled.

From the development given in § 9, p. 27, it is evident, that to every number belonging to the field of

algebraic numbers :math:`\Omega`, there must exist a corresponding point upon the straight line. Whether to every real number there corresponds a point cannot in general be established, but depends upon the geometry to which we have reference.

However, it is always possible to generalize the original system of points, straight lines, and planes by the addition of “ideal” or “irrational” elements, so that, upon any straight line of the corresponding geometry, a point corresponds without exception to every system of three real numbers. By the adoption of suitable conventions, it may also be seen that, in this generalized geometry, all of the axioms I–V are valid. This geometry, generalized by the addition of irrational elements, is nothing else than the ordinary analytic geometry of space.

----

.. rubric:: Footnotes

.. toctree::
   :hidden:

   de
   summary
   notes
