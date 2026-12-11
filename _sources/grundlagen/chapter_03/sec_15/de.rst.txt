:layout: book
:type: de
:language: de
:canonical_id: § 15
:breadcrumb_title: § 15
:order: 15
:subtitle: Die Streckenrechnung auf Grund des Pascalschen Satzes
:folios: 0038, 0039, 0040, 0041
:page: 32–35
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s15:

§ 15
====

.. rst-class:: german-source

Der im vorigen Paragraph bewiesene Pascalsche Satz setzt uns in den Stand, in die Geometrie eine Rechnung mit Strecken einzuführen, in der die Rechnungsregeln für reelle Zahlen sämtlich unverändert gültig sind.

Statt des Wortes „congruent“ und des Zeichens :math:`\equiv` bedienen wir uns in der Streckenrechnung des Wortes „gleich“ und des Zeichens :math:`=`.

Wenn :g:`A`, :g:`B`, :g:`C` drei Punkte einer Geraden sind und :g:`B` zwischen :g:`A` und :g:`C` liegt, so bezeichnen wir :math:`c = AC` als die *Summe* der beiden Strecken :math:`a = AB` und :math:`b = BC` und setzen

.. math::

   c = a + b.

.. picture:: 0039.g1.svg
   :alt: Streckenaddition c = a + b aus aneinander gesetzten Strecken AB und BC.
   :caption: **Streckenaddition.** Summe c = a + b zweier kollinearer Strecken.

Die Strecken :g:`a <0039.g1:a>` und :g:`b <0039.g1:b>` heissen *kleiner* als :g:`c <0039.g1:c>`, in Zeichen:

.. math::

   a < c, \quad b < c,

und :g:`c <0039.g1:c>` heisst *grösser* als :g:`a <0039.g1:a>` und :g:`b <0039.g1:b>`, in Zeichen:

.. math::

   c > a, \quad c > b.

Aus den linearen Congruenzaxiomen IV 1—3 entnehmen wir leicht, dass für die eben definirte Addition der Strecken das associative Gesetz

.. math::

   a + (b + c) = (a + b) + c

sowie das commutative Gesetz

.. math::

   a + b = b + a

gültig ist.

Um das Produkt einer Strecke :g:`a <0039.g2:a>` in eine Strecke :g:`b <0039.g2:b>` geometrisch zu definiren, bedienen wir uns folgender Construktion. Wir wählen zunächst eine beliebige Strecke, die für die ganze Betrachtung die nämliche bleibt, und bezeichnen dieselbe mit 1. Nunmehr tragen wir auf dem einen Schenkel eines rechten Winkels vom Scheitel :g:`O <0039.g2:O>` aus die Strecke :g:`1 <0039.g2:1>` und ferner ebenfalls vom Scheitel :g:`O <0039.g2:O>` aus die Strecke :g:`b <0039.g2:b>` ab; sodann tragen wir auf dem anderen Schenkel die Strecke :g:`a <0039.g2:a>` ab. Wir verbinden die Endpunkte der Strecken :g:`1 <0039.g2:1>` und :g:`a <0039.g2:a>` durch eine Gerade und ziehen zu dieser Geraden durch den Endpunkt der Strecke :g:`b <0039.g2:b>` eine Parallele; dieselbe möge auf dem anderen Schenkel eine Strecke :g:`c <0039.g1:c>` abschneiden: dann nennen wir diese Strecke :g:`c <0039.g1:c>` das *Produkt* der Strecke :g:`a <0039.g2:a>` in die Strecke :g:`b <0039.g2:b>` und bezeichnen sie mit

.. math::

   c = ab.

.. picture:: 0039.g2.svg
   :alt: Fig. 21 — Geometrische Multiplikation c = ab mittels rechter Winkel und Parallelen.
   :caption: **Fig. 21.** Construction des Streckenprodukts ab mit Einheitsstrecke 1.

Wir wollen vor Allem beweisen, dass für die eben definirte Multiplikation der Strecken das commutative Gesetz

.. math::

   ab = ba

gültig ist. Zu dem Zwecke construiren wir zuerst auf die oben festgesetzte Weise die Strecke ab. Ferner tragen wir auf dem ersten Schenkel des rechten Winkels die Strecke :g:`a <0040.g1:a>` und auf dem anderen Schenkel die Strecke :g:`b <0040.g1:bv>` ab, verbinden den Endpunkt der Strecke :g:`1 <0040.g1:1>` mit dem Endpunkt von :g:`b <0040.g1:bv>` auf dem anderen Schenkel durch eine Gerade und ziehen zu dieser Geraden durch den Endpunkt von :g:`a <0040.g1:a>` auf dem ersten Schenkel eine Parallele: dieselbe schneidet auf dem anderen Schenkel die Strecke ba ab; in der That fällt diese Strecke ba, wie die Figur 22 zeigt, wegen der Parallelität der punktirten Hülfslinien nach dem Pascalschen Satze (Satz 21) mit der vorhin construirten Strecke ab zusammen.

.. picture:: 0040.g1.svg
   :alt: Fig. 22 — Beweis des commutativen Gesetzes ab = ba nach dem Pascalschen Satz.
   :caption: **Fig. 22.** Commutatives Gesetz der Streckenmultiplikation (ab = ba).

Um für unsere Multiplikation der Strecken das associative Gesetz

.. math::

   a(bc) = (ab)c

.. picture:: 0040.g2.svg
   :alt: Fig. 23 — Beweis des associativen Gesetzes a(bc) = (ab)c mittels Pascalschen Satzes.
   :caption: **Fig. 23.** Associatives Gesetz der Streckenmultiplikation a(bc) = (ab)c.

zu beweisen, construiren wir erst die Strecke :g:`d = bc <0040.g2:d>`, dann :g:`da <0040.g2:da>`, ferner die Strecke :g:`e = ba <0040.g2:e>` und dann :math:`ec`. Dass die Endpunkte von :g:`da <0040.g2:da>` und :math:`ec` zusammenfallen, ist wiederum auf Grund des Pascalschen Satzes aus der Figur 23 unmittelbar ersichtlich und mit Benutzung des bereits bewiesenen commutativen Gesetzes folgt hieraus die obige Formel für das associative Gesetz der Streckenmultiplikation.

Endlich gilt in unserer Streckenrechnung auch das distributive Gesetz

.. math::

   a(b + c) = ab + ac.

Um dasselbe zu beweisen, construiren wir die Strecken :g:`ab <0041.g1:ab>`, :g:`ac <0041.g1:ac>` und :g:`a(b + c) <0041.g1:abc>` und ziehen dann durch den Endpunkt der Strecke :g:`c <0041.g1:c>` (s. Figur 24) eine Parallele zu dem anderen Schenkel des rechten Winkels. Die Congruenz der beiden rechtwinkligen in der Figur 24 schraffirten Dreiecke und die Anwendung des Satzes von der Gleichheit der Gegenseiten im Parallelogramm liefert dann den gewünschten Nachweis.

.. picture:: 0041.g1.svg
   :alt: Fig. 24 — Beweis des distributiven Gesetzes a(b + c) = ab + ac in der Streckenrechnung.
   :caption: **Fig. 24.** Distributives Gesetz der Streckenrechnung a(b + c) = ab + ac.

Sind :g:`b <0039.g1:b>` und :g:`c <0039.g1:c>` zwei beliebige Strecken, so giebt es stets eine Strecke :g:`a <0039.g1:a>`, sodass :math:`c = ab` wird; diese Strecke :g:`a <0039.g1:a>` wird mit :math:`\frac{c}{b}` bezeichnet und der *Quotient* von :g:`c <0039.g1:c>` durch :g:`b <0039.g1:b>` genannt.
