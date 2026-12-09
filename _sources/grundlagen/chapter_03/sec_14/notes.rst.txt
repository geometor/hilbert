:layout: book
:type: notes
:canonical_id: § 14 (Notes)
:breadcrumb_title: Notes
:order: 14
:folios: 0034, 0035, 0036, 0037, 0038
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-notes-s14:

§ 14: Demonstration of Pascal's Theorem — Notes
===============================================

.. rubric:: Historical, Philological & Cross-Repository Commentary

GEOMETOR Commentary & Cross-Repository Notes
--------------------------------------------

1. The Pappus–Pascal Bridge (`geometor/pappus` ↔ `geometor/hilbert`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Section 14 is one of the crown jewels of the entire GEOMETOR workspace, uniting ``geometor/pappus``, ``geometor/euclid``, and ``geometor/hilbert``:

* **Terminological Clarification (*Pascalscher Satz* = Pappus's Hexagon Theorem)**: Following :person:`Hermann Wiener <wiener>` (:cite:`Wiener 1891 <wiener:1891>`) and :person:`Friedrich Schur <schur>` (:cite:`Schur 1898 <schur:1898>`), :person:`Hilbert <hilbert>` calls `Theorem 21` *"Pascal's Theorem"* (*der Pascalsche Satz*) because two intersecting straight lines form a degenerate conic section in :person:`Blaise Pascal <pascal>`'s 1640 mystic hexagram theorem. Historically, however, this exact theorem on two straight lines was discovered and proved 1,300 years earlier by :person:`Pappus of Alexandria <pappus>` in Book VII, Propositions 138–139 of his *Mathematical Collection* (:cite:`*Synagoge* <pappus:synagoge>`, modeled in ``geometor/pappus``!).
* **Affine Specialization**: In projective space (``geometor/pappus``), if :math:`A, B, C` and :math:`A', B', C'` lie on two lines, the three cross-join intersections :math:`L = CB' \cap BC'`, :math:`M = CA' \cap AC'`, and :math:`N = BA' \cap AB'` are collinear. Sending the line :math:`LM` to the line at infinity via the Parallel Axiom (`III`) yields Hilbert's affine `Theorem 21`:

  .. math::

     CB' \parallel BC' \;\land\; CA' \parallel AC' \implies BA' \parallel AB'.

* **Why Congruence Proves Pappus Without Continuity**: In :person:`Euclid <euclid>`'s :ref:`Book V <euclid:book-v>`, :person:`Eudoxus <eudoxus>`'s proportion definition (:ref:`V.Def.5 <euclid:v.def.5>`) invokes arbitrary integer multiples :math:`mA \gtreqless nB`, which tacitly presupposes :ref:`V.Def.4 <euclid:v.def.4>` (**Archimedes's Axiom**). :person:`Hilbert <hilbert>` bypasses :ref:`Book V <euclid:book-v>` completely! Using only right-angle congruence and inscribed cyclic quadrilaterals (:ref:`Euclid III.21 <euclid:iii.21>`–:ref:`22 <euclid:iii.22>`, proved from `I–IV` at the end of § 7), he proves right-triangle projection operators commute (:math:`\alpha\beta c \equiv \beta\alpha c`), which immediately forces `Theorem 21`, which in § 15 forces **commutativity of segment multiplication** :math:`ab = ba`!

2. From *Streckenrechnung* to Book VI Similarity (`§§ 15–17`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Look at the sheer elegance of §§ 15–16:

1. :person:`René Descartes <descartes>` (*La Géométrie*, 1637) defined segment multiplication via Thales's parallel-line proportion—assuming proportion was already known from :ref:`Book V <euclid:book-v>`!
2. :person:`Hilbert <hilbert>` reverses the logical arrow: he *defines* :math:`c = ab` geometrically by the parallel construction (`§ 15`), proves the field laws `(1–16)` directly from Pappus's Theorem (`Theorem 21`), *defines* proportion :math:`a : b = a' : b'` as :math:`ab' = ba'` (`§ 16`), and *deduces* general triangle similarity (`Theorem 22`, :ref:`Euclid VI.4 <euclid:vi.4>`) via a stunning symmetric construction using the incenter :math:`S` (intersection of the three angle bisectors) and the distributive law!

Cross-Repository Concordance Links
----------------------------------

*(See the full* :ref:`Euclid–Hoenen–Hilbert–Pappus Master Concordance <concordance>` *for complete tables.)*

* **§ 13, § 14, § 15, § 16, § 17** (:ref:`concordance-sec-13-17-proportion`): Develops a purely geometric segment arithmetic (Streckenrechnung) from planar Axioms I–IV, proving Pappus's (Pascal's) Hexagon Theorem via cyclic-quadrilateral congruences to establish commutative multiplication ab = ba and Euclid's :ref:`Book VI <euclid:book-vi>` theory of similar triangles without Archimedes's Axiom.
  - :external+elements:doc:`Euclid — Book V (V.Def.4–5) & Book VI (VI.1–4) <elements2/index>`: Resolves a 2,200-year structural gulf in Euclid: whereas :ref:`Book V <euclid:book-v>`–:ref:`VI <euclid:book-vi>` rests similarity on Eudoxus's Archimedean Definitions :ref:`V.Def.4 <euclid:v.def.4>`–:ref:`5 <euclid:v.def.5>`, Hilbert constructs an exact geometric field of segments from planar Axioms I–IV alone, proving Thales's similarity theorem (:ref:`VI.2 <euclid:vi.2>` / Theorem 23) without Continuity.
  - :external+hoenen:doc:`Hoenen — Caput III–IV (Incommensurables & Exact Ratios) <de_noetica_geometriae/caput-4/index>`: Illuminates the purely geometric vs. arithmetic nature of ratio and proportion without infinite limiting processes (Grenzprozesse).
  - :external+pappus:doc:`Pappus — Synagoge Book VII, Props. 138–139 (Pappus's Hexagon Theorem) <theorems/hexagon-theorem/index>`: Direct cornerstone bridge: Hilbert's 'Pascal's Theorem' (Theorem 21, § 14) IS Pappus's Hexagon Theorem for two intersecting lines with parallel opposite sides! Hilbert gives an ingenious cyclic-quadrilateral congruence proof of αβc ≡ βαc and uses it in § 15 to prove commutativity of segment multiplication ab = ba.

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
   * - `0034 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0034.png>`__
     - 28
     - Fig. 16 (``0034.g1.svg``)
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0034.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0034.notes.rst>`__)
   * - `0035 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0035.png>`__
     - 29
     - Fig. 17 (``0035.g1.svg``); Fig. 18 (``0035.g2.svg``)
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0035.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0035.notes.rst>`__)
   * - `0036 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0036.png>`__
     - 30
     - Fig. 19 (``0036.g1.svg``)
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0036.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0036.notes.rst>`__)
   * - `0037 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0037.png>`__
     - 31
     - Fig. 20 (``0037.g1.svg``)
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0037.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0037.notes.rst>`__)
   * - `0038 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0038.png>`__
     - 32
     - —
     - Text Split Anchors (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0038.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0038.notes.rst>`__)
