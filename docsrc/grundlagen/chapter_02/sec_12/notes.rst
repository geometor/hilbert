:layout: book
:type: notes
:canonical_id: § 12 (Notes)
:breadcrumb_title: Notes
:order: 12
:folios: 0030, 0031, 0032
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-notes-s12:

§ 12: Independence of the Axiom of Continuity (Non-Archimedean Geometry) — Notes
================================================================================

.. rubric:: Historical, Philological & Cross-Repository Commentary

GEOMETOR Commentary & Cross-Repository Notes
--------------------------------------------

1. Relative Consistency and the Arithmetic Foundation (`§ 9`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Chapter II marks a watershed in mathematical logic: before 1899, consistency of non-Euclidean geometries (Beltrami, :person:`Klein <klein>`, :person:`Poincaré <poincare>`) was argued by modeling hyperbolic space *inside Euclidean geometry*. :person:`Hilbert <hilbert>` goes one level deeper in § 9 by modeling **Euclidean geometry itself** inside a countable algebraic subfield :math:`\Omega \subset \mathbb{R}`:

.. math::

   \Omega = \mathbb{Q}\text{-closure under } \omega \mapsto \sqrt{1 + \omega^2}.

Two profound consequences emerge for the GEOMETOR ecosystem:

* **Exact Symbolic Algebra (`geometor/model` Resonance)**: Notice that :person:`Hilbert <hilbert>` does *not* need the uncountable Dedekind-Cantor real continuum :math:`\mathbb{R}` to satisfy Axioms `I–V` (prior to *Vollständigkeit*)! His minimal model :math:`\Omega` consists entirely of **exact symbolic algebraic radicals**—precisely the mathematical universe inhabited by `geometor/model` and SymPy!
* **Hoenen's Epistemological Observation (`Caput I § 6, fn. 14` & `Caput V § 4`)**: By reducing geometric compatibility to "*the arithmetic of the domain* :math:`\Omega`", § 9 confirms :person:`Hoenen <hoenen>`'s diagnosis that *Grundlagen der Geometrie* relies on the prior consistency and intuitive intelligibility of arithmetic; pushing the Consistency Problem one step further to arithmetic itself launched **Hilbert's Second Problem (1900)**—and eventually collided with Kurt Gödel's Second Incompleteness Theorem (1931).

2. Why Axiom IV 6 Cannot Be Proved (`§ 11` & Euclid `I.4`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Compare § 11 with :person:`Heath <heath>`'s commentary on :ref:`Euclid I.4 <euclid:i.4>` (Vol. I, pp. 249–250): for two thousand years geometers tried to *prove* SAS from linear segment equality and angle equality alone. :person:`Hilbert <hilbert>`'s § 11 model settles why every such attempt was doomed: the norm :math:`\|(dx, dy, dz)\| = \sqrt{(dx + dy)^2 + dy^2 + dz^2}` is a bona fide translation-invariant normed space (Minkowski/Banach norm whose unit ball in :math:`z=0` is the tilted ellipse :math:`(x+y)^2 + y^2 = 1`), so segments add linearly along every line (`IV 3`) while Euclidean angle measure satisfies `IV 4–5`, yet rotation fails to preserve segment length! Hence without `IV 6`, linear congruence and angular congruence remain uncoupled.

3. Hilbert's Algebraic Non-Archimedean Field :math:`\Omega(t)` (`§ 12`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Where :person:`Giuseppe Veronese <veronese>` (:cite:`Veronese 1891/1894 <veronese:1894>`) required hundreds of pages of intricate synthetic intuition to build a non-Archimedean continuum, :person:`Hilbert <hilbert>` constructs :math:`\Omega(t)` in two pages by letting :math:`t` be an indeterminate larger than every integer :math:`n \in \mathbb{N}`, so :math:`1/t` acts as an exact algebraic **infinitesimal**. In Chapter IV (`§ 19`), this very field :math:`\Omega(t)` will separate *inhaltsgleich* from *flächengleich* triangles!

Cross-Repository Concordance Links
----------------------------------

*(See the full* :ref:`Euclid–Hoenen–Hilbert–Pappus Master Concordance <concordance>` *for complete tables.)*

* **§ 9, § 10, § 11, § 12** (:ref:`concordance-sec-09-12-metamathematics`): Constructs Hilbert's minimal countable Pythagorean field Ω (closed under +, −, ×, ÷, and √(1+ω²)) to prove relative consistency of Axioms I–V, and builds explicit analytic countermodels establishing the mutual independence of Parallels (III), SAS Congruence (IV 6), and Continuity (V).
  - :external+euclid:doc:`Euclid — Post. 5; I.4; V.Def.4 <heath/volume_I/book_i/postulates/commentary>`: Proves rigorously by analytic models that neither Euclid's Parallel Postulate (:ref:`Post. 5 <euclid:i.post.5>`), nor SAS Congruence (:ref:`I.4 <euclid:i.4>` / IV 6), nor Archimedes's Principle (:ref:`V.Def.4 <euclid:v.def.4>`) can be deduced from the remaining axioms.
  - :external+hoenen:doc:`Hoenen — Caput I § 6 fn. 14; Caput V § 1.1 & § 4 <de_noetica_geometriae/caput-5/index>`: Demonstrates Hoenen's thesis that Hilbert proves geometric non-contradiction only relative to the arithmetic of algebraic/real numbers Ω, leaving the consistency and intuition of number foundational.

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Primary source witness: David Hilbert, *Grundlagen der Geometrie*, *Festschrift zur Feier der Enthüllung des Gauss-Weber-Denkmals in Göttingen*, I. Theil (Leipzig: B. G. Teubner, 1899; Wellesley College copy of Helen A. Merrill, Göttingen, May 1902).

.. list-table::
   :header-rows: 1
   :widths: 12 10 24 54

   * - Folio
     - 1899 p.
     - Calibrated Figures
     - Witness Notes & Archival Links
   * - `0030 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0030.png>`__
     - 24
     - —
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0030.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0030.notes.rst>`__)
   * - `0031 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0031.png>`__
     - 25
     - —
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0031.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0031.notes.rst>`__)
   * - `0032 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0032.png>`__
     - 26
     - —
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0032.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0032.notes.rst>`__)
