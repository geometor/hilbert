:layout: book
:type: de
:language: de
:canonical_id: § 17
:breadcrumb_title: § 17
:order: 17
:subtitle: Die Gleichungen der Geraden und Ebenen
:folios: 0043, 0044, 0045
:page: 37–39
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s17:

§ 17
====

.. rst-class:: german-source

Zu dem bisherigen System von Strecken fügen wir noch ein zweites ebensolches System von Strecken hinzu; die Strecken des neuen Systems denken wir uns durch ein Merkzeichen kenntlich gemacht und nennen sie dann „*negative*“ Strecken zum Unterschiede von den bisher betrachteten „*positiven*“ Strecken. Führen wir noch die durch einen einzigen Punkt bestimmte Strecke 0 ein, so gelten bei gehörigen Festsetzungen in dieser erweiterten Streckenrechnung sämtliche Rechnungsregeln für reelle Zahlen, die in § 13 zusammengestellt worden sind. Wir heben folgende specielle Thatsachen hervor:

* Es ist stets :math:`a \cdot 1 = 1 \cdot a = a`.
* Wenn :math:`ab = 0`, so ist entweder :math:`a = 0` oder :math:`b = 0`.
* Wenn :math:`a > b` und :math:`c > 0`, so folgt stets :math:`ac > bc`.

Wir nehmen nun in einer Ebene :math:`\alpha` durch einen Punkt :g:`O <0044.g1:O>` zwei zu einander senkrechte Gerade als festes rechtwinkliges Axenkreuz an und tragen dann die beliebigen Strecken :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` von :g:`O <0044.g1:O>` aus auf den beiden Geraden ab, und zwar nach der einen oder nach der anderen Seite hin, jenachdem die abzutragende Strecke :g:`x <0044.g1:x>` bez. :g:`y <0044.g1:y>` positiv oder negativ ist; sodann errichten wir die Lote in den Endpunkten der Strecken :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` und bestimmen den Schnittpunkt :g:`P <0044.g1:P>` dieser Lote: die Strecken :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` heissen die *Coordinaten* des Punktes :g:`P <0044.g1:P>`; jeder Punkt der Ebene :math:`\alpha` ist durch seine Coordinaten :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>`, die positive oder negative Strecken oder :math:`0` sein können, eindeutig bestimmt.

.. picture:: 0044.g1.svg
   :alt: Fig. 27 — Gleichung der Geraden l und ihrer Parallele l' im Coordinatensystem.
   :caption: **Fig. 27.** Lineare Gleichung der Geraden in der Streckenrechnung (§ 17).

Es sei :g:`l <0044.g1:l>` irgend eine Gerade in der Ebene :math:`\alpha`, die durch :g:`O <0044.g1:O>` und durch einen Punkt :g:`C <0044.g1:C>` mit den Coordinaten :g:`a <0044.g1:a>`, :g:`b <0044.g1:b>` gehe. Sind dann :g:`x <0044.g1:x>`, :g:`y <0044.g1:y>` die Coordinaten irgend eines Punktes von :g:`l <0044.g1:l>`, so finden wir leicht aus Satz 22

.. math::

   a : b = x : y \quad \text{oder} \quad bx - ay = 0

als die Gleichung der Geraden :g:`l <0044.g1:l>`. Ist :g:`l' <0044.g1:l1>` eine zu :g:`l <0044.g1:l>` parallele Gerade, die auf der :g:`x <0044.g1:x>`-Axe die Strecke :g:`c <0044.g1:c>` abschneidet, so gelangen wir zu der Gleichung der Geraden :g:`l' <0044.g1:l1>`, indem wir in der Gleichung der Geraden :g:`l <0044.g1:l>` die Strecke :g:`x <0044.g1:x>` durch die Strecke :math:`x - c` ersetzen; die gewünschte Gleichung lautet also

.. math::

   bx - ay - bc = 0.

Aus diesen Entwickelungen schliessen wir leicht auf eine Weise, die von dem Archimedischen Axiom unabhängig ist, dass jede Gerade in einer Ebene durch eine lineare Gleichung in den Coordinaten x, y dargestellt wird und umgekehrt jede solche lineare Gleichung eine Gerade darstellt, wenn die Coefficienten derselben in der betreffenden Geometrie vorkommende Strecken sind.

Die entsprechenden Resultate beweist man ebenso leicht in der räumlichen Geometrie.

Der weitere Aufbau der Geometrie kann von nun an nach den Methoden geschehen, die man in der analytischen Geometrie gemeinhin anwendet.

Wir haben bisher in diesem Kapitel III das Archimedische Axiom nirgends benutzt; setzen wir jetzt die Gültigkeit desselben voraus, so können wir den Punkten einer beliebigen Geraden im Raume reelle Zahlen zuordnen und zwar auf folgende Art.

Wir wählen auf der Geraden zwei beliebige Punkte aus und ordnen diesen die Zahlen :math:`0` und :math:`1` zu; sodann halbiren wir die durch sie bestimmte Strecke :math:`01` und bezeichnen den entstehenden Mittelpunkt mit :math:`\frac{1}{2}`, ferner den Mittelpunkt der Strecke :math:`0\frac{1}{2}` mit :math:`\frac{1}{4}` u. s. w.; nach :math:`n`-maliger Ausführung dieses Verfahrens gelangen wir zu einem Punkte, dem die Zahl :math:`\frac{1}{2^n}` zuzuordnen ist. Nun tragen wir die Strecke :math:`0\frac{1}{2^n}` an den Punkt :math:`0` sowohl nach der Seite des Punktes :math:`1` als auch nach der anderen Seite hin etwa :math:`m`-mal hintereinander ab und erteilen den so entstehenden Punkten die Zahlenwerte :math:`\frac{m}{2^n}` bez. :math:`-\frac{m}{2^n}`. Aus dem Archimedischen Axiom kann leicht geschlossen werden, dass auf Grund dieser Zuordnung sich jedem beliebigen Punkte der Geraden in eindeutig bestimmter Weise eine reelle Zahl zuordnen lässt und zwar so dass dieser Zuordnung folgende Eigenschaft zukommt: wenn :g:`A`, :g:`B`, :g:`C <0044.g1:C>` irgend drei Punkte der Geraden und bez. :math:`\alpha, \beta, \gamma` die zugehörigen reellen Zahlen sind und :g:`B` zwischen :g:`A` und :g:`C <0044.g1:C>` liegt, so erfüllen dieselben stets entweder die Ungleichung :math:`\alpha < \beta < \gamma` oder :math:`\alpha > \beta > \gamma`.

Aus den Entwicklungen in Kap. II § 9 leuchtet ein, dass dort für jede Zahl, die dem algebraischen Zahlkörper :math:`\Omega` angehört, notwendig ein Punkt der Geraden existiren muss, dem sie zugeordnet ist. Ob auch jeder anderen reellen Zahl ein Punkt entspricht, lässt sich im allgemeinen nicht entscheiden, sondern hängt von der vorgelegten Geometrie ab.

Dagegen ist es stets möglich, das ursprüngliche System von Punkten, Geraden und Ebenen so durch „ideale“ oder „irrationale“ Elemente zu erweitern, dass auf irgend einer Geraden der entstehenden Geometrie jedem System von drei reellen Zahlen ohne Ausnahme ein Punkt zugeordnet ist. Durch gehörige Festsetzung kann zugleich erreicht werden, dass in der erweiterten Geometrie sämtliche Axiome I—V gültig sind. Diese (durch Hinzufügung der irrationalen Elemente) erweiterte Geometrie ist keine andere als die gewöhnliche analytische Geometrie des Raumes.
