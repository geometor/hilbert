:layout: book
:type: de
:language: de
:canonical_id: § 27
:breadcrumb_title: § 27
:order: 27
:subtitle: Die Gleichung der Geraden auf Grund der neuen Streckenrechnung
:folios: 0069, 0070, 0071, 0072
:page: 63–66
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s27:

§ 27
====

.. rst-class:: german-source

Wir haben in § 24 bis § 26 mittelst der in § 24 angeführten Axiome und unter Voraussetzung der Gültigkeit des Desarguesschen Satzes in der Ebene eine Streckenrechnung eingeführt, in welcher das commutative Gesetz der Addition, die associativen Gesetze der Addition und Multiplikation, sowie die beiden distributiven Gesetze gültig sind. Wir wollen in diesem Paragraphen zeigen, in welcher Weise auf Grund dieser Streckenrechnung eine analytische Darstellung der Punkte und Geraden in der Ebene möglich ist.

Definition. Wir bezeichnen in der Ebene die beiden angenommenen festen Geraden durch den Punkt :g:`O <0070.g1:O>` als die :g:`X <0070.g1:X>`- und :g:`Y <0070.g1:Y>`-Axe und denken uns irgend einen Punkt :g:`P <0070.g1:P>` der Ebene durch die Strecken :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` bestimmt, die man auf der :g:`X <0070.g1:X>`- bez. :g:`Y <0070.g1:Y>`-Axe erhält, wenn man durch :g:`P <0070.g1:P>` zu diesen Axen Parallelen zieht. Diese Strecken :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` heissen *Coordinaten* des Punktes :g:`P <0070.g1:P>`. Auf Grund der neuen Streckenrechnung und mit Hülfe des Desarguesschen Satzes gelangen wir zu der folgenden Thatsache:

.. _grundlagen-de-thm-34:

.. enunciation::

   **Satz 34.** *Die Coordinaten* :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` *der Punkte auf einer beliebigen Geraden erfüllen stets eine Streckengleichung von der Gestalt:*

   .. math::

      ax + by + c = 0;

   *in dieser Gleichung stehen die Strecken* :math:`a, b` *notwendig* **linksseitig** *von den Coordinaten* :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>`; *die Strecken* :math:`a, b` *sind niemals beide Null und* :math:`c` *ist eine beliebige Strecke.*

   *Umgekehrt: jede Streckengleichung der beschriebenen Art stellt stets eine Gerade in der zu Grunde gelegten ebenen Geometrie dar.*

.. picture:: 0070.g1.svg
   :alt: Fig. 46 — Gleichung ex = y einer Geraden l durch den Nullpunkt O in den Coordinatenaxen X, Y
   :caption: **Fig. 46.**

Beweis. Wir nehmen zunächst an, die Gerade :g:`l <0070.g1:l>` gehe durch :g:`O <0070.g1:O>`. Ferner sei :g:`C <0070.g1:C>` ein bestimmter von :g:`O <0070.g1:O>` verschiedener Punkt auf :g:`l <0070.g1:l>` und :g:`P <0070.g1:P>` ein beliebiger Punkt auf :g:`l <0070.g1:l>`; :g:`C <0070.g1:C>` habe die Coordinaten :g:`OA <0070.g1:O; 0070.g1:A>`, :g:`OB <0070.g1:O; 0070.g1:B>` und :g:`P <0070.g1:P>` habe die Coordinaten :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>`; wir bezeichnen die Verbindungsgerade der Endpunkte von :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` mit :g:`g <0070.g1:g>`. Endlich ziehen wir durch den Endpunkt der Strecke :g:`1 <0070.g1:1>` auf der :g:`X <0070.g1:X>`-Axe eine Parallele :g:`h <0070.g1:h>` zu :g:`AB <0070.g1:/ A B />`; diese Parallele schneide auf der :g:`Y <0070.g1:Y>`-Axe die Strecke :g:`e <0070.g1:e>` ab. Aus der zweiten Aussage des Desarguesschen Satzes folgt leicht, dass die Gerade :g:`g <0070.g1:g>` stets parallel zu :g:`AB <0070.g1:/ A B />` läuft. Da somit auch :g:`g <0070.g1:g>` stets zu :g:`h <0070.g1:h>` parallel ist, so folgt für die Coordinaten :g:`x <0070.g1:x>`, :g:`y <0070.g1:y>` des beliebigen Punktes :g:`P <0070.g1:P>` auf :g:`l <0070.g1:l>` die Streckengleichung

.. math::

   ex = y.

Nunmehr sei :g:`l' <0071.g1:l1>` eine beliebige Gerade in unserer Ebene; dieselbe schneide auf der :g:`X <0071.g1:X>`-Axe die Strecke :math:`c = OO'` ab. Wir ziehen ferner die Gerade :g:`l <0071.g1:l>` durch :g:`O <0071.g1:O>` parallel zu :g:`l' <0071.g1:l1>`. Es sei :g:`P' <0071.g1:P1>` ein beliebiger Punkt auf :g:`l' <0071.g1:l1>`; die Parallele durch :g:`P' <0071.g1:P1>` zur :g:`X <0071.g1:X>`-Axe treffe die Gerade :g:`l <0071.g1:l>` in :g:`P <0071.g1:P>` und schneide auf der :g:`Y <0071.g1:Y>`-Axe die Strecke :math:`y = OB` ab; ferner mögen die Parallelen durch :g:`P <0071.g1:P>` und :g:`P' <0071.g1:P1>` zur :g:`Y <0071.g1:Y>`-Axe auf der :g:`X <0071.g1:X>`-Axe die Strecken :math:`x = OA` und :math:`x' = OA'` abschneiden.

Wir wollen nun beweisen, dass die Streckengleichung

.. math::

   x' = x + c

besteht. Zu diesem Zwecke ziehen wir :g:`O'C <0071.g1:/ O1 C />` parallel zur Einheitsgeraden, ferner :g:`CD <0071.g1:/ C D />` parallel zur :g:`X <0071.g1:X>`-Axe und :g:`AD <0071.g1:/ A D />` parallel zur :g:`Y <0071.g1:Y>`-Axe; dann läuft unsere Behauptung darauf hinaus, dass

.. math::

   A'D \;\text{parallel}\; O'C

sein muss.

.. picture:: 0071.g1.svg
   :alt: Fig. 47 — Beweis von x' = x + c für eine beliebige Gerade l' parallel l nach Dr. von Schaper
   :caption: **Fig. 47.**

Wir construiren noch :g:`D' <0071.g1:D1>` als Schnittpunkt der Geraden :g:`CD <0071.g1:/ C D />` und :g:`A'P' <0071.g1:/ A1 D1 />` und ziehen :g:`O'C' <0071.g1:/ O1 C1 />` parallel zur :g:`Y <0071.g1:Y>`-Axe.

Da in den Dreiecken :g:`OCP <0071.g1:< O C P >>` und :g:`O'C'P' <0071.g1:< O1 C1 P1 >>` die Verbindungsgeraden entsprechender Ecken parallel laufen, so folgt mittelst der zweiten Aussage des Desarguesschen Satzes, dass

.. math::

   CP \;\text{parallel}\; C'P'

sein muss; auf gleiche Weise lehrt die Betrachtung der Dreiecke :math:`ACP` und :math:`A'C'P'`, dass

.. math::

   AC \;\text{parallel}\; A'C'

ist. Da somit in den Dreiecken :g:`ACD <0071.g1:< A C D >>` und :g:`C'A'O' <0071.g1:< O1 A1 C1 >>` die entsprechenden Seiten einander parallel laufen, so treffen sich die Geraden :g:`AC' <0071.g1:A; 0071.g1:C1>`, :g:`CA' <0071.g1:C; 0071.g1:A1>`, :g:`DO' <0071.g1:D; 0071.g1:O1>` in einem Punkte und die Betrachtung der beiden Dreiecke :g:`C'A'D <0071.g1:C1; 0071.g1:A1; 0071.g1:D>` und :g:`ACO' <0071.g1:A; 0071.g1:C; 0071.g1:O1>` zeigt dann, dass :g:`A'D <0071.g1:/ A1 D />` und :g:`CO' <0071.g1:/ O1 C />` einander parallel sind.

Aus den beiden bisher gefundenen Streckengleichungen

.. math::

   ex = y \quad \text{und} \quad x' = x + c

folgt sofort die weitere Gleichung

.. math::

   ex' = y + ec.

Bezeichnen wir schliesslich mit :math:`n` die Strecke, die zur Strecke :math:`1` addirt die Strecke :math:`0` liefert, so folgt, wie man leicht beweist, aus der letzten Gleichung

.. math::

   ex' + ny + nec = 0

und diese Gleichung ist von der Gestalt, wie der Satz 34 behauptet.

Die zweite Aussage des Satzes 34 erkennen wir nun ohne Mühe als richtig; denn eine jede vorgelegte Streckengleichung

.. math::

   ax + by + c = 0

lässt sich offenbar durch linksseitige Multiplikation mit einer geeigneten Strecke in die vorhin gefundene Gestalt

.. math::

   ex + ny + nec = 0

bringen.

Es sei noch ausdrücklich bemerkt, dass bei unseren Annahmen eine Streckengleichung von der Gestalt

.. math::

   xa + yb + c = 0,

in der die Strecken :math:`a, b` *rechtsseitig* von den Coordinaten :math:`x, y` stehen, im Allgemeinen *nicht* eine Gerade darstellt.

Wir werden in § 30 eine wichtige Anwendung von dem Satze 34 machen.
