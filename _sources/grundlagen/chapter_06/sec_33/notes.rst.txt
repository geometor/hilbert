:layout: book
:type: notes
:canonical_id: § 33 (Notes)
:breadcrumb_title: Notes
:order: 33
:folios: 0079, 0080
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-notes-s33:

§ 33: The Commutative Law of Multiplication for a Non-Archimedean Number System — Notes
=======================================================================================

.. rubric:: Historical, Philological & Cross-Repository Commentary

GEOMETOR Commentary & Cross-Repository Notes
--------------------------------------------

1. The Grand Projective-Algebraic Synthesis (`geometor/pappus` Culmination)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Chapters III, V, and VI together establish the fundamental dictionary of modern synthetic and algebraic geometry—connecting :person:`Pappus <pappus>` (`c. 340 AD`), :person:`Desargues <desargues>` (`1648`), and :person:`Hilbert <hilbert>` (`1899`):

.. list-table:: Hilbert's Geometric ↔ Algebraic Correspondence Dictionary
   :header-rows: 1
   :widths: 36 32 32

   * - Geometric Axiom System
     - Key Projective Theorem
     - Coordinate Algebraic Structure
   * - Planar `I 1–2, II, III` alone
     - Neither Desargues nor Pappus
     - Planar ternary ring (non-associative; § 23 model)
   * - `I 1–7, II, III` *(or planar + Desargues)*
     - :term:`Desargues's Theorem <desarguesscher-satz>` (`Theorem 32`)
     - Ordered **associative skew-field** :math:`D` (`Theorem 35`, e.g. :math:`\Omega(s, t)`)
   * - `I 1–7, II, III` + **Pappus/Pascal** *(or planar `I 1–2, II–IV`)*
     - :term:`Pappus's / Pascal's Theorem <pascalscher-satz>` (`Theorem 21`)
     - Ordered **commutative field** :math:`F` (:math:`ab = ba`, e.g. :math:`\Omega(t)`)
   * - `I 1–7, II, III, V` *(with Archimedes, even without Congruence!)*
     - Both Desargues & Pappus (`Theorem 36`)
     - Archimedean **commutative** subfield of :math:`\mathbb{R}` (`Theorem 38`)
   * - `I–V` + **Completeness** (*Vollständigkeit*)
     - Full Euclidean/Cartesian geometry
     - Unique real field :math:`\mathbb{R}`

*(Subsequent post-1899 footnote: in 1905 Gerhard Hessenberg proved purely synthetically that Pappus's Theorem implies Desargues's Theorem in any projective/affine plane, and in 1905 Joseph Wedderburn proved that every finite skew-field is commutative!)*

2. Hilbert's Twist Skew-Field :math:`\Omega(s, t)` (`§ 33`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:person:`Hilbert <hilbert>`'s § 33 construction (`Theorem 39`) is a tour de force of algebra: by forming iterated Laurent power series over two non-commuting indeterminates :math:`s, t` subject in the 1899 *editio princeps* (p. 74, folio ``0080``) to :math:`ts = -st`—revised by Hilbert in the 1900 French and 1902 English editions to

.. math::

   ts = 2st

so that products of positive elements remain positive under order law 15—he created what algebraists today call a **Hilbert–Mal'cev–Neumann twisted Laurent series division ring**. Every nonzero element :math:`S = s^m T_0 + s^{m+1} T_1 + \cdots` (:math:`T_0 \neq 0`) is invertible by recursive power-series comparison because :math:`T_0` lies in the commutative Laurent field :math:`\mathbb{Q}((t))` and conjugation :math:`T(t) s = s T(2t)` merely rescales :math:`t \mapsto 2t`, preserving positivity of the leading rational coefficient :math:`r_0`! Thus :math:`\Omega(s, t)` is simultaneously **ordered**, **non-Archimedean**, and **non-commutative**, giving birth to consistent 3D :term:`Non-Pascalian Geometry <nicht-pascalsche-geometrie>`.

Cross-Repository Concordance Links
----------------------------------

*(See the full* :ref:`Euclid–Hoenen–Hilbert–Pappus Master Concordance <concordance>` *for complete tables.)*

* **§ 31, § 32, § 33, § 34, § 35** (:ref:`concordance-sec-31-35-pascal-pappus`): Completes the algebraic classification of projective/affine geometries: proves every Archimedean ordered skew-field is commutative (Theorem 38, hence Pappus/Pascal holds under I, II, III, V without Congruence, Theorem 36), and constructs the non-commutative skew-field Ω(s, t) (1899: ts = -st; 1900/1902: ts = 2st, Theorem 39) to establish a consistent 3D non-Pascalian geometry (Theorem 37) when both Congruence IV and Archimedes V are dropped.
  - :ref:`Euclid V.Def.4 <euclid:v.def.4>` (:external+elements:doc:`geometor/elements <index>`, Archimedean Commutativity Force): Demonstrates that the Archimedean Axiom V forces any ordered division ring to be commutative (Theorem 38), thereby entailing Pappus/Pascal (Theorem 36) even when Congruence IV is entirely omitted!
  - :external+hoenen:doc:`Hoenen — Caput V § 1 & § 4 (Algebraic Models and Non-Commutative Number Systems) <de_noetica_geometriae/caput-5/index>`: Exemplifies Hilbert's algebraic model-building through formal Laurent-like power series over non-commuting indeterminates.
  - :external+pappus:doc:`Pappus — Synagoge Book VII, Props. 138–139 & Mystic Hexagram <theorems/hexagon-theorem/index>`: Culmination of the GEOMETOR pappus <-> hilbert nexus: proves that Pappus's Hexagon Theorem ('Pascal's Theorem' for degenerate conic = line pair) is strictly equivalent to the commutativity law ab = ba in the coordinate division ring, and constructs the first explicit non-Archimedean non-commutative ordered skew-field Ω(s, t) (with ts = 2st, Theorem 39) to build a 3D Desarguesian, non-Pascalian geometry (§ 34).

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
   * - `0079 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0079.png>`__
     - 73
     - —
     - Visually verified 1899 Teubner Festschrift scan. (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0079.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0079.notes.rst>`__)
   * - `0080 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0080.png>`__
     - 74
     - —
     - Visually verified 1899 Teubner Festschrift scan. (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0080.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0080.notes.rst>`__)
