:layout: book
:canonical_id: § 29
:breadcrumb_title: § 29
:order: 29
:folios: 0073, 0074, 0075, 0076
:page: 67–70
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Constructs a three-dimensional analytic geometry over any Desarguesian skew-field number system D and proves that all spatial incidence, order, and parallel axioms I, II, III are fulfilled.
:card_image: ../sec_23/0059.g1.svg
:media_style: vector

.. _grundlagen-en-s29:

§ 29. Construction of a Spatial Geometry by Means of a Desarguesian Number System
=================================================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

Now let any :term:`Desarguesian number system <desarguessches-zahlensystem>` :math:`D` be given; *it enables us to construct a spatial geometry in which Axioms* I, II, III *are all fulfilled.*

To see this, we conceive the system of any three numbers :math:`(x, y, z)` of the Desarguesian number system :math:`D` as a point, and the system of any four numbers :math:`(u : v : w : r)` in :math:`D`, of which the first three numbers are not simultaneously :math:`0`, as a plane; however, the systems :math:`(u : v : w : r)` and :math:`(au : av : aw : ar)`, where :math:`a` denotes any number in :math:`D` different from :math:`0`, shall represent the same plane. Let the holding of the equation

.. math::

   ux + vy + wz + r = 0

express that the point :math:`(x, y, z)` lies on the plane :math:`(u : v : w : r)`. Finally, we define a straight line by means of a system of two planes :math:`(u' : v' : w' : r')` and :math:`(u'' : v'' : w'' : r'')`, whenever it is not possible to find two numbers :math:`a', a''` in :math:`D` different from :math:`0` such that simultaneously

.. math::

   a'u' = a''u'', \quad a'v' = a''v'', \quad a'w' = a''w''.

A point :math:`(x, y, z)` is said to lie on this straight line :math:`[(u' : v' : w' : r'), (u'' : v'' : w'' : r'')]` if it is common to both planes :math:`(u' : v' : w' : r')` and :math:`(u'' : v'' : w'' : r'')`. Two straight lines that contain the same points are regarded as not distinct.

Applying Laws 1–11 of § 13, which by hypothesis hold for the numbers in :math:`D`, we arrive without difficulty at the result that in the spatial geometry just set up, Axioms I and III are all fulfilled.

In order that Axioms II of :term:`order <anordnung>` may also be satisfied, we make the following stipulations. Let

.. math::

   (x_1, y_1, z_1), \quad (x_2, y_2, z_2), \quad (x_3, y_3, z_3)

be any three points of a straight line

.. math::

   [(u' : v' : w' : r'), \; (u'' : v'' : w'' : r'')];

then the point :math:`(x_2, y_2, z_2)` shall be said to lie :term:`between <zwischen>` the other two if at least one of the six double inequalities

.. math::

   \begin{aligned}
   (1) && x_1 &< x_2 < x_3, & x_1 &> x_2 > x_3, \\
   (2) && y_1 &< y_2 < y_3, & y_1 &> y_2 > y_3, \\
   (3) && z_1 &< z_2 < z_3, & z_1 &> z_2 > z_3
   \end{aligned}

is fulfilled. If, say, one of the two double inequalities (1) holds, we easily conclude that either :math:`y_1 = y_2 = y_3` or necessarily one of the two double inequalities (2) must hold, and likewise that either :math:`z_1 = z_2 = z_3` or one of the double inequalities (3) must hold. Indeed, from the equations

.. math::

   \begin{aligned}
   u'x_i + v'y_i + w'z_i + r' &= 0, \\
   u''x_i + v''y_i + w''z_i + r'' &= 0, \\
   (i = 1, 2, 3)
   \end{aligned}

by left-sided multiplication of them by suitable numbers from :math:`D` and subsequent addition of the resulting equations, we derive a system of equations of the form

.. math::

   u'''x_i + v'''y_i + r''' = 0 \qquad (i = 1, 2, 3). \tag{4}

Herein the coefficient :math:`v'''` is certainly not :math:`0`, since otherwise the equality of the three numbers :math:`x_1, x_2, x_3` would follow. From

.. math::

   x_1 \lessgtr x_2 \lessgtr x_3

we conclude

.. math::

   u'''x_1 \lesseqqgtr u'''x_2 \lesseqqgtr u'''x_3,

and consequently on account of (4),

.. math::

   v'''y_1 + r''' \lesseqqgtr v'''y_2 + r''' \lesseqqgtr v'''y_3 + r''',

and therefore

.. math::

   v'''y_1 \lesseqqgtr v'''y_2 \lesseqqgtr v'''y_3,

and since :math:`v'''` is not :math:`0`, we have

.. math::

   y_1 \lesseqqgtr y_2 \lesseqqgtr y_3;

in each of these double inequalities, either the upper sign throughout, or the middle sign throughout, or the lower sign throughout is always to hold.

The considerations carried out show that the linear Axioms II 1–4 of order hold in our geometry. It remains yet to show that the planar Axiom II 5 is also valid in our geometry.

To this end, let a plane :math:`(u : v : w : r)` and a straight line :math:`[(u : v : w : r), (u' : v' : w' : r')]` in it be given. We stipulate that all points :math:`(x, y, z)` lying in the plane :math:`(u : v : w : r)` for which the expression :math:`u'x + v'y + w'z + r'` turns out to be less than or greater than :math:`0` shall lie on the one side or on the other side of that straight line, respectively, and we then have to prove that this stipulation is in agreement with the preceding one, which can easily be done.

We have thereby recognized that all Axioms I, II, III are fulfilled in the spatial geometry arising in the manner described above from the Desarguesian number system :math:`D`. Bearing in mind that :term:`Desargues's theorem <desarguesscher-satz>` is a consequence of Axioms I, II, III, we see that the fact just established represents the exact converse of the result at which we arrived in § 28.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
