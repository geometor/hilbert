:layout: book
:type: de
:language: de
:canonical_id: § 17
:breadcrumb_title: § 17
:order: 17
:folios: 0043, 0044, 0045
:page: 37–39
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s17:

§ 17: Die Gleichungen der Geraden und Ebenen
============================================

.. rubric:: David Hilbert — *Grundlagen der Geometrie* (Festschrift, Leipzig 1899)

Zu dem bisherigen System von Strecken fügen wir noch ein zweites ebensolches System von Strecken hinzu; die Strecken des neuen Systems denken wir uns durch ein Merkzeichen kenntlich gemacht und nennen sie dann „negative“ Strecken zum Unterschiede von den bisher betrachteten „positiven“ Strecken. Führen wir noch die durch einen einzigen Punkt bestimmte Strecke 0 ein, so gelten bei gehörigen Festsetzungen in dieser erweiterten Streckenrechnung sämtliche Rechnungsregeln für reelle Zahlen, die in § 13 zusammengestellt worden sind. Wir heben folgende specielle Thatsachen hervor:

* Es ist stets :math:`a \cdot 1 = 1 \cdot a = a`.
* Wenn :math:`ab = 0`, so ist entweder :math:`a = 0` oder :math:`b = 0`.
* Wenn :math:`a > b` und :math:`c > 0`, so folgt stets :math:`ac > bc`.

Wir nehmen nun in einer Ebene :math:`\alpha` durch einen Punkt :math:`O` zwei zu einander senkrechte Gerade als festes rechtwinkliges Axenkreuz an und tragen dann die beliebigen Strecken :math:`x, y` von :math:`O` aus auf den beiden Geraden ab, und zwar nach der einen oder nach der anderen Seite hin, jenachdem die abzutragende Strecke :math:`x` bez. :math:`y` positiv oder negativ ist; sodann errichten wir die Lote in den Endpunkten der Strecken :math:`x, y` und bestimmen den Schnittpunkt :math:`P` dieser Lote: die Strecken :math:`x, y` heissen die *Coordinaten* des Punktes :math:`P`; jeder Punkt der Ebene :math:`\alpha` ist durch seine Coordinaten :math:`x, y`, die positive oder negative Strecken oder :math:`0` sein können, eindeutig bestimmt.

.. picture:: 0044.g1.svg
   :alt: Fig. 27 — Rechtwinkliges Axenkreuz OX, OY mit Geraden l und Parallele l′
   :caption: **Fig. 27.**

Es sei :math:`l` irgend eine Gerade in der Ebene :math:`\alpha`, die durch :math:`O` und durch einen Punkt :math:`C` mit den Coordinaten :math:`a, b` gehe. Sind dann :math:`x, y` die Coordinaten irgend eines Punktes von :math:`l`, so finden wir leicht aus Satz 22

.. math::

   a : b = x : y \quad \text{oder} \quad bx - ay = 0

als die Gleichung der Geraden :math:`l`. Ist :math:`l'` eine zu :math:`l` parallele Gerade, die auf der :math:`x`-Axe die Strecke :math:`c` abschneidet, so gelangen wir zu der Gleichung der Geraden :math:`l'`, indem wir in der Gleichung der Geraden :math:`l` die Strecke :math:`x` durch die Strecke :math:`x - c` ersetzen; die gewünschte Gleichung lautet also

.. math::

   bx - ay - bc = 0.

Aus diesen Entwickelungen schliessen wir leicht auf eine Weise, die von dem Archimedischen Axiom unabhängig ist, dass jede Gerade in einer Ebene durch eine lineare Gleichung in den Coordinaten x, y dargestellt wird und umgekehrt jede solche lineare Gleichung eine Gerade darstellt, wenn die Coefficienten

derselben in der betreffenden Geometrie vorkommende Strecken sind.

Die entsprechenden Resultate beweist man ebenso leicht in der räumlichen Geometrie.

Der weitere Aufbau der Geometrie kann von nun an nach den Methoden geschehen, die man in der analytischen Geometrie gemeinhin anwendet.

Wir haben bisher in diesem Kapitel III das Archimedische Axiom nirgends benutzt ; setzen wir jetzt die Gültigkeit desselben voraus, so können wir den Punkten einer beliebigen Geraden im Raume reelle Zahlen zuordnen und zwar auf folgende Art.

Wir wählen auf der Geraden zwei beliebige Punkte aus und ordnen diesen die Zahlen :math:`0` und :math:`1` zu; sodann halbiren wir die durch sie bestimmte Strecke :math:`01` und bezeichnen den entstehenden Mittelpunkt mit :math:`\frac{1}{2}`, ferner den Mittelpunkt der Strecke :math:`0\frac{1}{2}` mit :math:`\frac{1}{4}` u. s. w.; nach :math:`n`-maliger Ausführung dieses Verfahrens gelangen wir zu einem Punkte, dem die Zahl :math:`\frac{1}{2^n}` zuzuordnen ist. Nun tragen wir die Strecke :math:`0\frac{1}{2^n}` an den Punkt :math:`0` sowohl nach der Seite des Punktes :math:`1` als auch nach der anderen Seite hin etwa :math:`m`-mal hintereinander ab und erteilen den so entstehenden Punkten die Zahlenwerte :math:`\frac{m}{2^n}` bez. :math:`-\frac{m}{2^n}`. Aus dem Archimedischen Axiom kann leicht geschlossen werden, dass auf Grund dieser Zuordnung sich jedem beliebigen Punkte der Geraden in eindeutig bestimmter Weise eine reelle Zahl zuordnen lässt und zwar so dass dieser Zuordnung folgende Eigenschaft zukommt: wenn :math:`A, B, C` irgend drei Punkte der Geraden und bez. :math:`\alpha, \beta, \gamma` die zugehörigen reellen Zahlen sind und :math:`B` zwischen :math:`A` und :math:`C` liegt, so erfüllen dieselben stets entweder die Ungleichung :math:`\alpha < \beta < \gamma` oder :math:`\alpha > \beta > \gamma`.

Aus den Entwicklungen in Kap. II § 9 leuchtet ein, dass dort für jede Zahl, die dem algebraischen Zahlkörper :math:`\Omega` angehört, notwendig ein Punkt der Geraden existiren muss, dem sie zugeordnet ist. Ob auch jeder anderen reellen Zahl ein Punkt entspricht, lässt sich im allgemeinen nicht entscheiden, sondern hängt von der vorgelegten Geometrie ab.

Dagegen ist es stets möglich, das ursprüngliche System von Punkten, Geraden und Ebenen so durch „ideale“ oder „irrationale“ Elemente zu erweitern, dass auf irgend einer Geraden der entstehenden Geometrie jedem System von drei reellen Zahlen ohne Ausnahme ein Punkt zugeordnet ist. Durch gehörige Festsetzung kann zugleich erreicht werden, dass in der erweiterten Geometrie sämtliche Axiome I — V gültig sind. Diese (durch Hinzufügung der irrationalen Elemente) erweiterte Geometrie ist keine andere als die gewöhnliche analytische Geometrie des Raumes.

----

.. rubric:: Fussnoten
