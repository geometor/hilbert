:layout: book
:type: de
:language: de
:canonical_id: § 21
:breadcrumb_title: § 21
:order: 21
:folios: 0052, 0053, 0054, 0055
:page: 46–49
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s21:

§ 21. Die Inhaltsgleichheit und das Flächenmass
===============================================

.. rst-class:: german-source

§ 21. Die Inhaltsgleichheit und das Flächenmass.
------------------------------------------------

In § 20 haben wir gefunden, dass inhaltsgleiche Polygone stets gleiches Flächenmass haben. Diese Aussage lässt sich auch umkehren.

.. picture:: 0052.g1.svg
   :alt: Fig. 34 — Zwei rechtwinklige Dreiecke ABC und AB'C' mit gemeinsamem rechtem Winkel bei A und parallelen Verbindungsstrecken BC' und CB'
   :caption: Fig. 34.

Um diese Umkehrung zu beweisen, betrachten wir zunächst zwei Dreiecke :g:`ABC <0052.g1:< A B C >>` und :g:`AB'C' <0052.g1:< A B1 C1 >>` mit gemeinsamem rechten Winkel bei :g:`A <0052.g1:A>`. Die Flächenmasse dieser beiden Dreiecke drücken sich durch die Formeln

.. math::

   F(ABC) &= \tfrac{1}{2} AB \cdot AC, \\
   F(AB'C') &= \tfrac{1}{2} AB' \cdot AC'

aus. Nehmen wir an, dass diese beiden Flächenmasse einander gleich sind, so folgt:

.. math::

   AB \cdot AC = AB' \cdot AC'

oder

.. math::

   AB : AB' = AC' : AC

und hieraus ergiebt sich nach Satz 23, dass die beiden Geraden :math:`BC'` und :math:`B'C` einander parallel sind und sodann erweisen sich nach Satz 27 die beiden Dreiecke :math:`BC'B'` und :math:`BC'C` als inhaltsgleich. Durch Hinzufügen des Dreiecks :math:`ABC'` folgt, dass die beiden Dreiecke :math:`ABC` und :math:`AB'C'` einander inhaltsgleich sind. Wir haben damit erkannt, dass zwei rechtwinklige Dreiecke mit gleichem Flächenmass auch stets einander inhaltsgleich sind.

Nehmen wir jetzt ein beliebiges Dreieck mit der Grundlinie :math:`g` und der Höhe :math:`h`, so ist dasselbe nach Satz 27 inhaltsgleich einem rechtwinkligen Dreieck mit den beiden Katheten :math:`g` und :math:`h`; und da das ursprüngliche Dreieck offenbar dasselbe Flächenmass wie das rechtwinklige Dreieck besitzt, so folgt, dass in der letzten Betrachtung die Einschränkung auf rechtwinklige Dreiecke nicht nötig war; damit haben wir erkannt, dass *zwei beliebige Dreiecke mit gleichem Flächenmass auch stets einander inhaltsgleich sind.*

Es sei nunmehr ein beliebiges Polygon :math:`P` mit dem Flächenmass :math:`g` vorgelegt; :math:`P` zerfalle in :math:`n` Dreiecke mit den Flächenmassen bez. :math:`g_1, g_2, \dots, g_n`; dann ist

.. math::

   g = g_1 + g_2 + \dots + g_n.

.. picture:: 0053.g1.svg
   :alt: Fig. 35 — Dreieck ABC mit Grundlinie AB = g, unterteilt in g_1, g_2, ..., g_n durch A_1, A_2, ..., A_{n-1}, und Höhe h = 1
   :caption: **Fig. 35.**

Wir construiren nun ein Dreieck :math:`ABC` mit der Grundlinie :math:`AB = g` und der Höhe :math:`h = 1` und markiren auf der Grundlinie die Punkte :math:`A_1, A_2, \dots, A_{n-1}`, sodass

.. math::

   g_1 = AA_1, \quad g_2 = A_1A_2, \; \dots, \; g_{n-1} = A_{n-2}A_{n-1}, \quad g_n = A_{n-1}B

ausfällt. Da die Dreiecke innerhalb des Polygons :math:`P` bez. die gleichen Flächenmasse besitzen, wie die Dreiecke :math:`AA_1C, A_1A_2C, \dots, A_{n-2}A_{n-1}C, A_{n-1}BC`, so sind sie nach dem vorhin Bewiesenen diesen auch inhaltsgleich; folglich ist das Polygon :math:`P` einem Dreiecke mit der Grundlinie :math:`g` und der Höhe :math:`h = 1` inhaltsgleich. Hieraus folgt mit Hülfe von Satz 24, dass zwei Polygone mit gleichem Flächenmass einander stets inhaltsgleich sind.

Die beiden in diesem und dem vorigen Paragraph gefundenen Thatsachen fassen wir in den folgenden Satz zusammen:

.. _grundlagen-de-thm-30:

Satz 30. *Zwei inhaltsgleiche Polygone haben stets das gleiche Flächenmass;* und umgekehrt: *Zwei Polygone mit gleichem Flächenmass sind stets einander inhaltsgleich.*

Insbesondere müssen zwei inhaltsgleiche Rechtecke mit einer gemeinsamen Seite auch in den anderen Seiten übereinstimmen. Auch folgt der Satz:

.. _grundlagen-de-thm-31:

Satz 31. Zerlegt man ein Rechteck durch Gerade in mehrere Dreiecke und lässt auch nur eines dieser Dreiecke fort, so kann man mit den übrigen Dreiecken das Rechteck nicht mehr ausfüllen.

Dieser Satz 31 ist von *F. Schur* [#f0054-1]_ und *W. Killing* [#f0054-2]_ mit Hülfe des Archimedischen Axioms bewiesen und von *O. Stolz* [#f0054-3]_ als Axiom hingestellt worden. Im Vorstehenden ist gezeigt, dass derselbe völlig unabhängig von dem Archimedischen Axiom gilt. Der Satz 31 reicht übrigens zur Begründung :ref:`des Euklidischen Satzes von der Gleichheit der Höhen in inhaltsgleichen Dreiecken auf gleicher Grundlinie <euclid:i.39>` (Satz 28) an sich nicht aus, wenn man von der Anwendung des Archimedischen Axioms absieht.

Zum Beweise der Sätze 28, 29, 30 haben wir wesentlich die in Kapitel III § 15 eingeführte Streckenrechnung benutzt, und da diese im Wesentlichen auf dem Pascalschen Satze (Satz 21) beruht, so erweist sich für die Lehre von den Flächeninhalten der Pascalsche Satz als der wichtigste Baustein. Wir erkennen leicht, dass auch umgekehrt aus den Sätzen 27 und 28 der Pascalsche Satz wieder gewonnen werden kann.

Von zwei Polygonen :math:`P` und :math:`Q` nennen wir :math:`P` *inhaltskleiner* bez. *inhaltsgrösser* als :math:`Q`, je nachdem das Flächenmass :math:`F(P)` kleiner oder grösser als :math:`F(Q)` ausfällt. Es ist nach dem Vorstehenden klar, dass die Begriffe inhaltsgleich, inhaltskleiner und inhaltsgrösser sich gegenseitig ausschliessen. Ferner erkennen wir leicht, dass ein Polygon, welches ganz im Inneren eines anderen Polygons liegt, stets inhaltskleiner als dieses sein muss.

Hiermit haben wir die wesentlichen Sätze der Lehre von den Flächeninhalten begründet.

----

.. [#f0054-1] Sitzungsberichte der Dorpater Naturf. Ges. 1892.

.. [#f0054-2] Grundlagen der Geometrie, Bd. 2, Absch. 5, § 5, 1898.

.. [#f0054-3] Monatshefte für Math. und Phys., Jahrgang 5, 1894.
