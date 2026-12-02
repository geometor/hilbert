:layout: book
:canonical_id: § 2
:breadcrumb_title: § 2
:order: 2
:folios: 0011, 0012
:page: 5–6
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Axiom Group I comprises seven incidence axioms—two planar (I 1–2) and five spatial (I 3–7)—governing how points, straight lines, and planes determine one another and establishing Theorems 1 and 2 on linear and planar intersections.
:card_image: ../sec_03/0013.g1.svg
:media_style: vector

.. _grundlagen-en-s2:

§ 2: Axiom Group I: Axioms of Incidence
=======================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

The axioms of this group establish an :term:`incidence <verknuepfung>` relation among the concepts explained above—points, straight lines, and planes—and read as follows:\ [#fn_en_s2_1]_

**I 1.** Two mutually distinct points :math:`A, B` always determine a straight line :math:`a`; we write :math:`AB = a` or :math:`BA = a`.

In place of “determine” we shall also employ other locutions—for instance, :math:`A` “lies upon” :math:`a`, :math:`A` “is a point of” :math:`a`, :math:`a` “passes through” :math:`A` “and through” :math:`B`, :math:`a` “joins” :math:`A` “and” or “with” :math:`B`, and so forth. When :math:`A` lies upon :math:`a` and also upon another straight line :math:`b`, we likewise use the expression: “the straight lines” :math:`a` “and” :math:`b` “have the point :math:`A` in common,” and the like.

**I 2.** Any two mutually distinct points of a straight line determine that straight line; that is, if :math:`AB = a` and :math:`AC = a`, and :math:`B \neq C`, then :math:`BC = a` as well.

**I 3.** Three points :math:`A, B, C` not lying upon one and the same straight line always determine a plane :math:`\alpha`; we write :math:`ABC = \alpha`.

We also employ the locutions: :math:`A, B, C` “lie in” :math:`\alpha`; :math:`A, B, C` “are points of” :math:`\alpha`, and so forth.

**I 4.** Any three points :math:`A, B, C` of a plane :math:`\alpha` that do not lie upon one and the same straight line determine that plane :math:`\alpha`.

**I 5.** If two points :math:`A, B` of a straight line :math:`a` lie in a plane :math:`\alpha`, then every point of :math:`a` lies in :math:`\alpha`.

In this case we say: the straight line :math:`a` lies in the plane :math:`\alpha`, and so forth.

**I 6.** If two planes :math:`\alpha, \beta` have a point :math:`A` in common, then they have at least one further point :math:`B` in common.

**I 7.** Upon every straight line there exist at least two points, in every plane at least three points not lying on one straight line, and in space there exist at least four points not lying in one plane.

Axioms I 1–2 contain statements solely concerning points and straight lines—that is, concerning the elements of plane geometry—and shall therefore be called the *plane axioms of Group I*, in distinction from Axioms I 3–7, which I designate briefly as the *space axioms*.

Among the theorems that follow from Axioms I 1–7, I mention only these two:

.. _grundlagen-en-thm-1:

**Theorem 1.** Two straight lines in a plane have either one point or no point in common; two planes have either no point or a straight line in common; a plane and a straight line not lying in it have either no point or one point in common.

.. _grundlagen-en-thm-2:

**Theorem 2.** Through a straight line and a point not lying upon it, as well as through two distinct straight lines having a point in common, there passes always one and only one plane.

----

.. rubric:: Footnotes

.. [#fn_en_s2_1] Axioms I 1–2 axiomatize both existence (:ref:`Euclid I.Post.1 <euclid:i.post.1>`) and uniqueness (:ref:`Euclid I.Post.2 <euclid:i.post.2>` and the classical interpolated axiom that two straight lines cannot enclose a space, cf. :ref:`Euclid I.CN commentary <euclid:i.cn.commentary.other_axioms>`) of the straight line through two points; Axioms I 3–6 and Theorems 1–2 correspond to solid incidence in :ref:`Euclid XI.1 <euclid:xi.1>`, :ref:`XI.2 <euclid:xi.2>`, and :ref:`XI.3 <euclid:xi.3>`.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
