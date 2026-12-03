:layout: book
:type: notes
:canonical_id: § 38 (Notes)
:breadcrumb_title: Notes
:order: 38
:folios: 0088, 0089, 0090, 0091
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-notes-s38:

§ 38: The Representation of Algebraic Numbers and of Integral Rational Functions as Sums of Squares — Notes
===========================================================================================================

.. rubric:: Historical, Philological & Cross-Repository Commentary

GEOMETOR Commentary & Cross-Repository Notes
--------------------------------------------

1. From *Streckenübertrager* (1899) to *Eichmass* (Later Editions) & `geometor/elements`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In ``geometor/elements`` and :person:`Euclid <euclid>`'s :ref:`Book I <euclid:book-i>`, straightedge (:ref:`Postulate 1 <euclid:i.post.1>`–:ref:`2 <euclid:i.post.2>`) and collapsible/modern compass (:ref:`Postulate 3 <euclid:i.post.3>`, :ref:`I.2 <euclid:i.2>`–:ref:`I.3 <euclid:i.3>`) generate quadratic field extensions via line-circle and circle-circle intersections (:ref:`Euclid I.1 <euclid:i.1>`, :ref:`I.22 <euclid:i.22>`). Why does Chapter VII replace the full compass with a **transferer of segments** (:term:`Streckenübertrager <streckenuebertrager>` in 1899; Townsend: *"transferer of segments"*)?

* Because **Axioms** `I–V` (**without** *Vollständigkeit*) **never mention circles intersecting circles!** Axiom `IV 1` only guarantees laying off a given segment :math:`AB` along a given straight line from a point :math:`A'`.
* In later editions (e.g., 7th ed., 1930), :person:`Hilbert <hilbert>` sharpened this instrument even further to the **fixed-unit gauge** (:term:`Eichmass <eichmass>`), which can only lay off a *single fixed unit segment* :math:`1` along any ray—because once parallel lines (`Problem 2`, cf. :ref:`Euclid I.31 <euclid:i.31>`) are constructible, any segment ratio can be transferred via parallels using a single fixed unit!
* Look at **Fig. 49** (`0085.g2.svg`, `§ 36`, `Problem 5`): to drop a perpendicular without drawing intersecting circles (:ref:`Euclid I.11 <euclid:i.11>`–:ref:`I.12 <euclid:i.12>`), :person:`Hilbert <hilbert>` lays off four equal radii :math:`AB = AC = AD = AE` from :math:`A` along the base line and two oblique rays through :math:`A`; by Thales's semicircle theorem (:ref:`Euclid III.31 <euclid:iii.31>`), :math:`\angle BDC` and :math:`\angle BEC` are right angles, so :math:`BD` and :math:`CE` are two altitudes of :math:`\triangle BCF` meeting at its orthocenter :math:`H`, making the third line :math:`FH` strictly perpendicular to :math:`BC` using **straightedge and segment-transferer alone**!

2. Birth of Real Algebraic Geometry & Hilbert's 17th Problem (`§§ 37–39`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sections 37–39 bridge synthetic constructive geometry (`geometor/elements`) with deep algebraic number theory:

* **Why Compass > Segment-Transferer (`§ 37`)**: Every coordinate in :math:`\Omega` (`§ 9`) is built from sums of squares :math:`\sqrt{\alpha^2 + \beta^2}`, so *all algebraic conjugates* of every number in :math:`\Omega` are real (**totally real**). By contrast, a circle can intersect a line whenever :math:`\alpha > 0` numerically, even if an algebraic conjugate of :math:`\alpha` is negative! Thus :math:`\sqrt{2\sqrt{2} - 2}` (constructible by intersecting a unit circle with :math:`x = \sqrt{2} - 1`) has imaginary conjugate :math:`\sqrt{-2\sqrt{2} - 2}` and **cannot** lie in :math:`\Omega`!
* **1899 Teubner Witness Note (`§ 38`, p. 83 / folio 0089)**: In the ternary Diophantine equation following `Theorem 42`, the 1899 Teubner printing erroneously sets :math:`\alpha\xi^2 + \beta\eta^2 + \gamma\xi^2 = 0` with a repeated :math:`\xi` in the third term, although the line immediately below correctly lists the three unknowns :math:`\xi, \eta, \zeta`. Our edition emits the mathematically intended :math:`\alpha\xi^2 + \beta\eta^2 + \gamma\zeta^2 = 0` and records the witness typo here and in an editorial footnote.
* **Hilbert's 17th Problem (`§ 38`, `Theorem 43`)**: Proving `Theorem 43` (every positive-definite univariate polynomial over :math:`\mathbb{Q}` is a quotient of sums of squares) led :person:`Hilbert <hilbert>` at the end of § 38 to ask whether every positive-definite rational function in :math:`n` variables over :math:`\mathbb{Q}` is a sum of squares of rational functions—posed one year later in Paris as **Hilbert's Seventeenth Problem (1900)** and solved affirmatively in 1927 by Emil Artin via Artin–Schreier real closed fields!

Cross-Repository Concordance Links
----------------------------------

*(See the full* :ref:`Euclid–Hoenen–Hilbert–Pappus Master Concordance <concordance>` *for complete tables.)*

* **§ 36, § 37, § 38, § 39, Conclusion** (:ref:`concordance-sec-36-39-constructions`): Characterizes geometric constructions executable with straightedge and segment-transferer (Streckenübertrager / Eichmass) via totally positive algebraic extensions and sums of squares (Theorems 40–44), closing with Hilbert's manifesto on 'purity of method' (Reinheit der Methode), Dehn's 1900 solution of Hilbert's Third Problem on polyhedral volume, and Townsend's 1902 Appendix on Hilbert's topological Lie-group foundations.
  - :external+euclid:doc:`Euclid — Post. 1–3; Book I, Props. 1–3, 9–12, 22–23, 31; Book XI (Polyhedra) <heath/volume_I/book_i/propositions/01/commentary>`: Determines exactly which Euclidean straightedge-and-compass problems (Post. 1–3) can be solved without circle-circle intersections using only a straightedge and segment-transferer (Streckenübertrager / Eichmass), linking geometry to totally real quadratic number towers and sums of squares.
  - :external+hoenen:doc:`Hoenen — Caput III–V (Constructibility, Existence, and Purity of Method) <de_noetica_geometriae/caput-5/index>`: Echoes Hilbert's concluding methodological principle of 'purity of method' (Reinheit der Methode): employing in every proof only those axioms intrinsically demanded by the nature of the proposition.
  - :external+pappus:doc:`Pappus — Synagoge Book III & VII (Plane, Solid, and Linear Construction Problems) <theorems/cross-ratios-harmonics/index>`: Refines Pappus's ancient classification of plane (ruler-and-compass) problems by splitting quadratic extensions √α into Pythagorean sums of squares (constructible by ruler + segment-transferer) vs. general positive radicals requiring full compass intersections.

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
   * - `0088 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0088.png>`__
     - 82
     - —
     - Visually verified 1899 Teubner Festschrift scan. (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0088.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0088.notes.rst>`__)
   * - `0089 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0089.png>`__
     - 83
     - —
     - Visually verified 1899 Teubner Festschrift scan. (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0089.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0089.notes.rst>`__)
   * - `0090 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0090.png>`__
     - 84
     - —
     - Visually verified 1899 Teubner Festschrift scan. (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0090.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0090.notes.rst>`__)
   * - `0091 <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0091.png>`__
     - 85
     - —
     - Visually verified 1899 Teubner Festschrift scan. (`folio <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0091.rst>`__ · `notes <https://github.com/geometor/hilbert/blob/main/resources/grundlagen/folios/0091.notes.rst>`__)
