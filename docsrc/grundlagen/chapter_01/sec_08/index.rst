:layout: book
:canonical_id: § 8
:breadcrumb_title: § 8
:order: 8
:folios: 0025
:page: 19
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes
:excerpt: Axiom Group V introduces Archimedes's Axiom as a single linear continuity axiom guaranteeing that finitely many repeated copies of any segment eventually surpass any given point along a straight line.
:card_image: 0025.g1.svg
:media_style: vector

.. _grundlagen-en-s8:

§ 8: Axiom Group V: Axiom of Continuity (Archimedes's Axiom)
============================================================

.. rubric:: David Hilbert — *Foundations of Geometry* (GEOMETOR Semantic Translation from the 1899 Teubner Witness)

This axiom makes possible the introduction of the concept of continuity into geometry; in order to state it, we must first establish a convention concerning the equality of two segments on a straight line. For this purpose we may either take the axioms of segment congruence as our basis and accordingly designate congruent segments as “equal,” or, on the basis of Axiom Groups I–II, determine by suitable constructions (cf. Chap. V, § 24) how a segment is to be laid off from a point of a given straight line so that a definite new segment “equal” to it arises. After such a convention, the :term:`Archimedean Axiom <archimedisches-axiom>` reads as follows:\ [#fn_en_s8_1]_

**V.** Let :g:`A_1 <0025.g1:A1>` be an arbitrary point on a straight line :g:`a <0025.g1:[ A An ]>` between the arbitrarily given points :g:`A <0025.g1:A>` and :g:`B <0025.g1:B>`; let us then construct the points :g:`A_2 <0025.g1:A2>`, :g:`A_3 <0025.g1:A3>`, :g:`A_4 <0025.g1:A4>`, :math:`\dots`, so that :g:`A_1 <0025.g1:A1>` lies between :g:`A <0025.g1:A>` and :g:`A_2 <0025.g1:A2>`, furthermore :g:`A_2 <0025.g1:A2>` lies between :g:`A_1 <0025.g1:A1>` and :g:`A_3 <0025.g1:A3>`, furthermore :g:`A_3 <0025.g1:A3>` lies between :g:`A_2 <0025.g1:A2>` and :g:`A_4 <0025.g1:A4>`, and so forth, and moreover the segments

.. math::

   AA_1, \quad A_1A_2, \quad A_2A_3, \quad A_3A_4, \quad \dots

are equal to one another: then in the sequence of points :g:`A_2 <0025.g1:A2>`, :g:`A_3 <0025.g1:A3>`, :g:`A_4 <0025.g1:A4>`, :math:`\dots` there always exists a point :g:`A_n <0025.g1:An>` such that :g:`B <0025.g1:B>` lies between :g:`A <0025.g1:A>` and :g:`A_n <0025.g1:An>`.

.. picture:: 0025.g1.svg
   :alt: Fig. 13 — Straight line carrying equally spaced Archimedean points A, A1, A2, A3, A4, ..., An-1, B, An with B between A and An (Axiom V).
   :caption: **Fig. 13.** Iterated equal segments surpassing B under Archimedes's Axiom (Axiom V).

The Archimedean Axiom is a *linear* axiom.

----

.. rubric:: Footnotes

.. [#fn_en_s8_1] Named after :person:`Archimedes <archimedes>` and rooted in :person:`Eudoxus <eudoxus>`'s criterion of comparability (:ref:`Euclid V.Def.4 <euclid:v.def.4>`) and the method of exhaustion (:ref:`Euclid X.1 <euclid:x.1>`). In the June 1899 Teubner first edition, Group V consists solely of Archimedes's Axiom; Hilbert added the second-order :term:`Axiom of Completeness <vollstaendigkeit>` (V 2) in 1900 (:cite:`Hilbert 1900 <hilbert:1900:zahlbegriff>`, :cite:`Laugel 1900 <hilbert:1900:french>`, and :cite:`Townsend 1902 <hilbert:1902:en>`), securing circle-circle intersections of the sort assumed in :ref:`Euclid I.1 <euclid:i.1>` over the full real continuum.

.. toctree::
   :hidden:

   de
   townsend
   summary
   notes
