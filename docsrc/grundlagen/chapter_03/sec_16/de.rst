:layout: book
:type: de
:language: de
:canonical_id: § 16
:breadcrumb_title: § 16
:order: 16
:subtitle: Die Proportionen und die Aehnlichkeitssätze
:folios: 0041, 0042, 0043
:page: 35–37
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s16:

§ 16
====

.. rst-class:: german-source

Mit Hülfe der eben dargelegten Streckenrechnung lässt sich *Euklids* Lehre von den Proportionen einwandsfrei und ohne Archimedisches Axiom in folgender Weise begründen.

**Erklärung.** Sind :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>`, :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` irgend vier Strecken, so soll die *Proportion*

.. math::

   a : b = a' : b'

nichts anderes bedeuten als die Streckengleichung

.. math::

   ab' = ba'.

**Definition.** Zwei Dreiecke heissen *ähnlich*, wenn entsprechende Winkel in ihnen congruent sind.

.. _grundlagen-de-thm-22:

.. enunciation::

   **Satz 22.** Wenn :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>` und :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` entsprechende Seiten in zwei ähnlichen Dreiecken sind, so gilt die Proportion

   .. math::

      a : b = a' : b'.

   :just:`[Euclid VI.4] <euclid:vi.4>`

**Beweis.** Wir betrachten zunächst den besonderen Fall, wo die von :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>` und :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` eingeschlossenen Winkel in beiden Dreiecken Rechte sind, und denken uns die beiden Dreiecke in ein und denselben rechten Winkel eingetragen. Wir tragen sodann vom Scheitel aus auf einem Schenkel die Strecke :g:`1 <0042.g1:1>` ab und ziehen durch den Endpunkt dieser Strecke :g:`1 <0042.g1:1>` die Parallele zu den beiden Hypotenusen; dieselbe schneide auf dem anderen Schenkel die Strecke :g:`e <0042.g1:e>` ab; dann ist nach unserer Definition des Streckenproduktes

.. math::

   b = ea, \quad b' = ea';

mithin haben wir

.. math::

   ab' = ba',

d. h.

.. math::

   a : b = a' : b'.

.. picture:: 0042.g1.svg
   :alt: Fig. 25 — Fundamentallemma der Aehnlichkeit für zwei rechtwinklige Dreiecke (Satz 22).
   :caption: **Fig. 25.** Proportionalsatz für rechtwinklige Dreiecke (Satz 22).

Nunmehr kehren wir zu dem allgemeinen Falle zurück. Wir construiren in jedem der beiden ähnlichen Dreiecke den Schnittpunkt :g:`S <0042.g2:S>` bez. :g:`S'` der drei Winkelhalbirenden und fällen von diesem die drei Lote :g:`r <0042.g2:ra>` bez. :math:`r'` auf die Dreiecksseiten; die auf diesen entstehenden Abschnitte bezeichnen wir mit

.. math::

   a_b, \; a_c, \; b_c, \; b_a, \; c_a, \; c_b

bez.

.. math::

   a'_b, \; a'_c, \; b'_c, \; b'_a, \; c'_a, \; c'_b.

.. picture:: 0042.g2.svg
   :alt: Fig. 26 — Inkreis-Construction zum allgemeinen Fundamentalsatz über Proportionen (Satz 23).
   :caption: **Fig. 26.** Allgemeiner Fundamentalsatz der Proportionen (Satz 23).

Der vorhin bewiesene spezielle Fall unseres Satzes liefert dann die Proportionen

.. math::

   \begin{aligned}
   a_b : r &= a'_b : r', & b_c : r &= b'_c : r', \\
   a_c : r &= a'_c : r', & b_a : r &= b'_a : r';
   \end{aligned}

aus diesen schliessen wir mittelst des distributiven Gesetzes

.. math::

   a : r = a' : r', \quad b : r = b' : r'

und folglich mit Rücksicht auf das commutative Gesetz der Multiplikation

.. math::

   a : b = a' : b'.

Aus dem eben bewiesenen Satze 22 entnehmen wir leicht den Fundamentalsatz in der Lehre von den Proportionen, der wie folgt lautet:

.. _grundlagen-de-thm-23:

.. enunciation::

   **Satz 23.** Schneiden zwei Parallele auf den Schenkeln eines beliebigen Winkels die Strecken :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>` bez. :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` ab, so gilt die Proportion

   .. math::

      a : b = a' : b'.

   Umgekehrt, wenn vier Strecken :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>`, :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` diese Proportion erfüllen und :g:`a <0042.g1:a>`, :g:`a' <0042.g1:a1>` und :g:`b <0042.g1:b>`, :g:`b' <0042.g1:b1>` je auf einem Schenkel eines beliebigen Winkels abgetragen werden, so sind die Verbindungsgeraden der Endpunkte von :g:`a <0042.g1:a>`, :g:`b <0042.g1:b>` bez. von :g:`a' <0042.g1:a1>`, :g:`b' <0042.g1:b1>` einander parallel. :just:`[Euclid VI.2] <euclid:vi.2>`
