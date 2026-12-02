:layout: book
:type: de
:language: de
:canonical_id: § 4
:breadcrumb_title: § 4
:order: 4
:folios: 0013, 0014, 0015
:page: 7–9
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s4:

§ 4: Folgerungen aus den Axiomen der Verknüpfung und der Anordnung
==================================================================

.. rubric:: David Hilbert — *Grundlagen der Geometrie* (Festschrift, Leipzig 1899)

Zunächst leiten wir aus den linearen Axiomen II 1 — 4 ohne Mühe folgende Sätze ab :

.. _grundlagen-de-thm-3:

**Satz 3.** Zwischen irgend zwei Punkten einer Geraden giebt es stets unbegrenzt viele Punkte.

.. _grundlagen-de-thm-4:

**Satz 4.** Sind irgend eine endliche Anzahl von Punkten einer Geraden gegeben, so lassen sich dieselben stets in einer Reihe :math:`A, B, C, D, E, \dots, K` anordnen, sodass :math:`B` zwischen :math:`A` einerseits und :math:`C, D, E, \dots, K` andererseits, ferner :math:`C` zwischen :math:`A, B` einerseits und :math:`D, E, \dots, K` andererseits, sodann :math:`D` zwischen :math:`A, B, C` einerseits und :math:`E, \dots, K` andererseits u. s. w. liegt. Ausser dieser Anordnung giebt es nur noch die umgekehrte Anordnung :math:`K, \dots, E, D, C, B, A`, die von der nämlichen Beschaffenheit ist.

.. picture:: 0013.g2.svg
   :alt: Fig. 4 — Reihe A, B, C, D, E, K auf einer Geraden (Satz 4).
   :caption: **Fig. 4.**

.. _grundlagen-de-thm-5:

**Satz 5.** Jede Gerade :math:`a`, welche in einer Ebene :math:`\alpha` liegt, trennt die übrigen Punkte dieser Ebene :math:`\alpha` in zwei Gebiete, von folgender Beschaffenheit: ein jeder Punkt :math:`A` des einen Gebietes bestimmt mit jedem Punkt :math:`B` des anderen Gebietes eine Strecke :math:`AB`, innerhalb derer ein Punkt der Geraden :math:`a` liegt; dagegen bestimmen irgend zwei Punkte :math:`A` und :math:`A'` ein und desselben Gebietes eine Strecke :math:`AA'`, welche keinen Punkt von :math:`a` enthält.

.. picture:: 0014.g1.svg
   :alt: Fig. 5 — Trennung einer Ebene durch eine Gerade a (Satz 5).
   :caption: **Fig. 5.**

**Erklärung.** Es seien :math:`A, A', O, B` vier Punkte einer Geraden :math:`a`, so dass :math:`O` zwischen :math:`A` und :math:`B`, aber nicht zwischen :math:`A` und :math:`A'` liegt; dann sagen wir: die Punkte :math:`A, A'` liegen in der Geraden :math:`a` auf ein und derselben Seite vom Punkte :math:`O`, und die Punkte :math:`A, B` liegen in der Geraden :math:`a` auf verschiedenen Seiten vom Punkte :math:`O`. Die sämtlichen auf ein und derselben Seite von :math:`O` gelegenen Punkte der Geraden :math:`a` heissen auch ein von :math:`O` ausgehender *Halbstrahl*; somit trennt jeder Punkt einer Geraden diese in zwei Halbstrahlen.

.. picture:: 0014.g2.svg
   :alt: Fig. 6 — Punkte A, A', O, B auf einer Geraden (Halbstrahlen).
   :caption: **Fig. 6.**

Indem wir die Bezeichnungen des Satzes 5 benutzen, sagen wir: die Punkte :math:`A, A'` liegen in der Ebene :math:`\alpha` auf ein und derselben Seite von der Geraden :math:`a` und die Punkte :math:`A, B` liegen in der Ebene :math:`\alpha` auf verschiedenen Seiten von der Geraden :math:`a`.

**Definition.** Ein System von Strecken AB, BC, CD, . . . , KL heisst ein Streckenzug, der die Punkte A und L miteinander verbindet ; dieser Streckenzug wird auch kurz mit ABCD . . . KL bezeichnet. Die Punkte innerhalb der Strecken AB, BC, CD, . . KL, sowie die Punkte A, B, C, D, . . . , K, L heissen insgesamt die Punkte des Streckenzuges. Fällt insbesondere der Punkt L mit dem Punkt A zusammen, so wird der Streckenzug ein Polygon genannt und als Polygon ABCD . . . K bezeichnet. Die Strecken AB, BC, CD, . . . , KA heissen auch die Seiten des Polygons. Die Punkte A, B,C,D, . . ., K heissen die Ecken des Polygons. Polygone mit 3, 4, . . . , n Ecken heissen bez. Dreiecke, Vierecke, . . . , n-Ecke.

Wenn die Ecken eines Polygons sämtlich von einander verschieden sind und keine Ecke des Polygons in eine Seite fällt und endlich irgend zwei Seiten eines Polygons keinen Punkt mit einander gemein haben, so heisst das Polygon einfach.

Mit Zuhülfenahme des Satzes 5 gelangen wir jetzt ohne erhebliche Schwierigkeit zu folgenden Sätzen:

.. _grundlagen-de-thm-6:

**Satz 6.** Ein jedes einfache Polygon, dessen Ecken sämtlich in einer Ebene :math:`\alpha` liegen, trennt die Punkte dieser Ebene :math:`\alpha`, die nicht dem Streckenzuge des Polygons angehören, in zwei Gebiete, ein Inneres und ein Aeusseres, von folgender Beschaffenheit: ist :math:`A` ein Punkt des Inneren (innerer Punkt) und :math:`B` ein Punkt des Aeusseren (äusserer Punkt), so hat jeder Streckenzug, der :math:`A` mit :math:`B` verbindet, mindestens einen Punkt mit dem Polygon gemein; sind dagegen :math:`A, A'` zwei Punkte des Inneren und :math:`B, B'` zwei Punkte des Aeusseren, so giebt es stets Streckenzüge, die :math:`A` mit :math:`A'` und :math:`B` mit :math:`B'` verbinden und keinen Punkt mit dem Polygon gemein haben. Es giebt Gerade in :math:`\alpha`, die ganz im Aeusseren des Polygons verlaufen, dagegen keine solche Gerade, die ganz im Inneren des Polygons verläuft.

.. picture:: 0015.g1.svg
   :alt: Fig. 7 — Einfaches Polygon mit inneren Punkten A, A' und äusseren Punkten B, B' (Satz 6).
   :caption: **Fig. 7.**

.. _grundlagen-de-thm-7:

**Satz 7.** Jede Ebene :math:`\alpha` trennt die übrigen Punkte des Raumes in zwei Gebiete von folgender Beschaffenheit: jeder Punkt :math:`A` des einen Gebietes bestimmt mit jedem Punkt :math:`B` des andern Gebietes eine Strecke :math:`AB`, innerhalb derer ein Punkt von :math:`\alpha` liegt; dagegen bestimmen irgend zwei Punkte :math:`A` und :math:`A'` eines und desselben Gebietes stets eine Strecke :math:`AA'`, die keinen Punkt von :math:`\alpha` enthält.

**Erklärung.** Indem wir die Bezeichnungen dieses Satzes 7 benutzen, sagen wir: die Punkte :math:`A, A'` liegen im Raume auf ein und derselben Seite von der Ebene :math:`\alpha` und die Punkte :math:`A, B` liegen im Raume auf verschiedenen Seiten von der Ebene :math:`\alpha`.

Der Satz 7 bringt die wichtigsten Thatsachen betreffs der Anordnung der Elemente im Raume zum Ausdruck; diese Thatsachen sind daher lediglich Folgerungen aus den bisher behandelten Axiomen und es bedurfte in der Gruppe II keines neuen räumlichen Axioms.
