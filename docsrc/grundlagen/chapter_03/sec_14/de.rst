:layout: book
:type: de
:language: de
:canonical_id: § 14
:breadcrumb_title: § 14
:order: 14
:subtitle: Beweis des Pascalschen Satzes
:folios: 0034, 0035, 0036, 0037, 0038
:page: 28–32
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s14:

§ 14
====

.. rst-class:: german-source

In diesem und dem folgenden Kapitel legen wir unserer Untersuchung die ebenen Axiome sämtlicher Gruppen mit Ausnahme des Archimedischen Axioms, d. h. die Axiome I 1—2 und II—IV zu Grunde. In dem gegenwärtigen Kapitel III gedenken wir Euklids Lehre von den Proportionen mittelst der genannten Axiome, d. h. *in der Ebene und unabhängig vom Archimedischen Axiom* zu begründen.

Zu dem Zwecke beweisen wir zunächst eine Thatsache, die ein besonderer Fall des bekannten Pascalschen Satzes aus der Lehre von den Kegelschnitten ist und die ich künftig kurz als den Pascalschen Satz bezeichnen will. Dieser Satz lautet:

.. picture:: 0034.g1.svg
   :alt: Fig. 16 — Pascalscher Satz für zwei sich schneidende Gerade mit Parallelen (Satz 21).
   :caption: **Fig. 16.** Pascalscher Satz auf zwei Geraden (Satz 21).

.. _grundlagen-de-thm-21:

.. enunciation::

   **Satz 21** [#f0034-1]_ **(Pascalscher Satz).** Es seien :g:`A <0034.g1:A>`, :g:`B <0034.g1:B>`, :g:`C <0034.g1:C>` bez. :g:`A' <0034.g1:A1>`, :g:`B' <0034.g1:B1>`, :g:`C' <0034.g1:C1>` je drei Punkte auf zwei sich schneidenden Geraden, die vom Schnittpunkte der Geraden verschieden sind; ist dann :g:`CB' <0034.g1:/ C B1 />` parallel :g:`BC' <0034.g1:/ B C1 />` und :g:`CA' <0034.g1:/ C A1 />` parallel :g:`AC' <0034.g1:/ A C1 />`, so ist auch :g:`BA' <0034.g1:/ B A1 />` parallel :g:`AB' <0034.g1:/ A B1 />`.

Um den Beweis für diesen Satz zu erbringen, führen wir zunächst folgende Bezeichnungsweise ein. In einem rechtwinkligen Dreiecke ist offenbar die Kathete :g:`a <0035.g1:a>` durch die Hypotenuse :g:`c <0035.g1:c>` und den von :g:`a <0035.g1:a>` und :g:`c <0035.g1:c>` eingeschlossenen Basiswinkel :g:`α <0035.g1:alpha>` eindeutig bestimmt: wir setzen kurz

.. math::

   a = \alpha c,

sodass das Symbol :math:`\alpha c` stets eine bestimmte Strecke bedeutet, sobald :g:`c <0035.g1:c>` eine beliebig gegebene Strecke und :g:`α <0035.g1:alpha>` ein beliebig gegebener spitzer Winkel ist.

.. picture:: 0035.g1.svg
   :alt: Fig. 17 — Rechtwinkliges Dreieck zum Operatoren-Beweis des Pascalschen Satzes.
   :caption: **Fig. 17.** Erster Beweis des Pascalschen Satzes über das rechtwinklige Dreieck.

Nunmehr möge :g:`c <0035.g1:c>` eine beliebige Strecke und :g:`α <0035.g1:alpha>`, :g:`β <0035.g2:< B A D )>` mögen zwei beliebige spitze Winkel bedeuten; wir behaupten, dass allemal die Streckencongruenz

.. math::

   \alpha\beta c \equiv \beta\alpha c

besteht und somit die Symbole :g:`α <0035.g1:alpha>`, :g:`β <0035.g2:< B A D )>` stets mit einander vertauschbar sind.

Um diese Behauptung zu beweisen, nehmen wir die Strecke :math:`c = AB` und tragen an diese Strecke in :g:`A <0035.g2:A>` zu beiden Seiten die Winkel :g:`α <0035.g2:< B A C )>` und :g:`β <0035.g2:< B A D )>` an. Dann fällen wir von :g:`B <0035.g2:B>` aus auf die anderen Schenkel dieser Winkel die Lote :g:`BC <0035.g2:/ B C />` und :g:`BD <0035.g2:/ B D />`, verbinden :g:`C <0035.g2:C>` mit :g:`D <0035.g2:D>` und fällen schliesslich von :g:`A <0035.g2:A>` aus das Lot :g:`AE <0035.g2:/ A E />` auf :g:`CD <0035.g2:/ C D />`.

.. picture:: 0035.g2.svg
   :alt: Fig. 18 — Zweiter Beweis des Pascalschen Satzes mit Hülfspunkt O und Kreiswinkelübertragung.
   :caption: **Fig. 18.** Hülfsfigur zum zweiten Beweis des Pascalschen Satzes (Satz 21).

Da die Winkel :g:`∠ACB <0035.g2:< A C B )>` und :g:`∠ADB <0035.g2:< A D B )>` Rechte sind, so liegen die vier Punkte :g:`A <0035.g2:A>`, :g:`B <0035.g2:B>`, :g:`C <0035.g2:C>`, :g:`D <0035.g2:D>` auf einem Kreise und demnach sind die beiden Winkel :g:`∠ACD <0035.g2:< A C D )>` und :g:`∠ABD <0035.g2:< A B D )>` als Peripheriewinkel auf derselben Sehne :g:`AD <0035.g2:/ A D />` einander congruent. Nun ist einerseits :g:`∠ACD <0035.g2:< A C D )>` zusammen mit dem :g:`∠CAE <0035.g2:< C A E )>` und andererseits :g:`∠ABD <0035.g2:< A B D )>` zusammen mit :g:`∠BAD <0035.g2:< B A D )>` je ein Rechter und folglich sind auch die Winkel :g:`∠CAE <0035.g2:< C A E )>` und :g:`∠BAD <0035.g2:< B A D )>` einander congruent, d. h. es ist

.. math::

   \angle CAE \equiv \beta,

und daher

.. math::

   \angle DAE \equiv \alpha.

Wir gewinnen nun unmittelbar die Streckencongruenzen

.. math::

   \begin{aligned}
   \beta c &\equiv AD, & \alpha c &\equiv AC, \\
   \alpha\beta c &\equiv \alpha(AD) \equiv AE, & \beta\alpha c &\equiv \beta(AC) \equiv AE,
   \end{aligned}

und hieraus folgt die Richtigkeit der vorhin behaupteten Congruenz.

Wir kehren nun zur Figur des Pascalschen Satzes zurück und bezeichnen den Schnittpunkt der beiden Geraden mit :g:`O <0036.g1:O>` und die Strecken :g:`OA <0036.g1:[ O a ]>`, :g:`OB`, :g:`OC`, :g:`OA' <0036.g1:[ O c1 ]>`, :g:`OB'`, :g:`OC'`, :g:`CB' <0034.g1:/ C B1 />`, :g:`BC' <0034.g1:/ B C1 />`, :g:`CA' <0034.g1:/ C A1 />`, :g:`AC' <0034.g1:/ A C1 />`, :g:`BA' <0034.g1:/ B A1 />`, :g:`AB' <0034.g1:/ A B1 />` bez. mit :g:`a <0036.g1:a>`, :g:`b <0036.g1:b>`, :g:`c <0036.g1:c>`, :g:`a' <0036.g1:a1>`, :g:`b' <0036.g1:b1>`, :g:`c' <0036.g1:c1>`, :g:`l <0036.g1:l>`, :g:`l^* <0036.g1:l>`, :g:`m <0036.g1:m>`, :g:`m^* <0036.g1:m>`, :g:`n <0036.g1:n>`, :g:`n^* <0036.g1:n>`.

.. picture:: 0036.g1.svg
   :alt: Fig. 19 — Kreisviereck und gleiche Peripheriewinkel im Pascalschen Beweis.
   :caption: **Fig. 19.** Kreiswinkelconstruction zum Beweis des Pascalschen Satzes.

Sodann fällen wir von :g:`O <0036.g1:O>` Lote auf :g:`l <0036.g1:l>`, :g:`m <0036.g1:m>`, :g:`n <0036.g1:n>`; das Lot auf :g:`l <0036.g1:l>` schliesse mit den beiden Geraden :g:`OA <0036.g1:[ O a ]>`, :g:`OA' <0036.g1:[ O c1 ]>` die spitzen Winkel :math:`\lambda', \lambda` ein und die Lote auf :g:`m <0036.g1:m>` bez. :g:`n <0036.g1:n>` mögen mit den Geraden :g:`OA <0036.g1:[ O a ]>` und :g:`OA' <0036.g1:[ O c1 ]>` die spitzen Winkel :math:`\mu', \mu` bez. :math:`\nu', \nu` bilden. Drücken wir nun diese drei Lote in der vorhin angegebenen Weise mit Hülfe der Hypotenusen und Basiswinkel in den betreffenden rechtwinkligen Dreiecken auf doppelte Weise aus, so erhalten wir folgende drei Streckencongruenzen

.. math::

   \begin{aligned}
   (1)\quad \lambda b' &\equiv \lambda' c, \\
   (2)\quad \mu a' &\equiv \mu' c, \\
   (3)\quad \nu a' &\equiv \nu' b.
   \end{aligned}

Da nach Voraussetzung :g:`l <0036.g1:l>` parallel :g:`l^* <0036.g1:l>` und :g:`m <0036.g1:m>` parallel :g:`m^* <0036.g1:m>` sein soll, so stimmen die von :g:`O <0036.g1:O>` auf :g:`l^* <0036.g1:l>` bez. :g:`m^* <0036.g1:m>` zu fällenden Lote mit den Loten auf :g:`l <0036.g1:l>` bez. :g:`m <0036.g1:m>` überein und wir erhalten somit

.. math::

   \begin{aligned}
   (4)\quad \lambda c' &\equiv \lambda' b, \\
   (5)\quad \mu c' &\equiv \mu' a.
   \end{aligned}

Wenn wir auf die Congruenz (3) links und rechts das Symbol :math:`\lambda'\mu` anwenden und bedenken, dass nach dem vorhin Bewiesenen die in Rede stehenden Symbole mit einander vertauschbar sind, so finden wir

.. math::

   \nu\lambda'\mu a' \equiv \nu'\mu\lambda' b.

In dieser Congruenz berücksichtigen wir links die Congruenz (2) und rechts (4); dann wird

.. math::

   \nu\lambda'\mu' c \equiv \nu'\mu\lambda c'

oder

.. math::

   \nu\mu'\lambda' c \equiv \nu'\lambda\mu c'.

Hierin berücksichtigen wir links die Congruenz (1) und rechts (5); dann wird

.. math::

   \nu\mu'\lambda b' \equiv \nu'\lambda\mu' a

oder

.. math::

   \lambda\mu'\nu b' \equiv \lambda\mu'\nu' a.

Wegen der Bedeutung unserer Symbole schliessen wir aus der letzten Congruenz sofort

.. math::

   \mu'\nu b' \equiv \mu'\nu' a

und hieraus

.. math::

   (6)\quad \nu b' \equiv \nu' a.

Fassen wir nun das von :g:`O <0036.g1:O>` auf :g:`n <0036.g1:n>` gefällte Lot in's Auge und fällen auf dasselbe Lote von :g:`A <0034.g1:A>` und :g:`B' <0034.g1:B1>` aus, so zeigt die Congruenz (6), dass die Fusspunkte der letzteren beiden Lote zusammenfallen, d. h. die Gerade :math:`n^* = AB'` steht zu dem Lote auf :g:`n <0036.g1:n>` senkrecht und ist mithin zu :g:`n <0036.g1:n>` parallel. Damit ist der Beweis für den Pascalschen Satz erbracht.

Wenn irgend eine Gerade, ein Punkt ausserhalb derselben und irgend ein Winkel gegeben ist, so kann man offenbar durch Abtragen dieses Winkels und Ziehen einer Parallelen eine Gerade finden, die durch den gegebenen Punkt geht und die gegebene Gerade unter dem gegebenen Winkel schneidet. Im Hinblick auf diesen Umstand dürfen wir uns zum Beweise des Pascalschen Satzes auch des folgenden einfachen Schlussverfahrens bedienen, das ich einer Mittheilung von anderer Seite verdanke.

Man ziehe durch :g:`B <0037.g1:B>` eine Gerade, die :g:`OA' <0037.g1:[ O D1 ]>` im Punkte :g:`D' <0037.g1:D1>` unter dem Winkel :g:`OCA' <0037.g1:< O C A1 )>` trifft, so dass die Congruenz

.. math::

   (1^*)\quad \angle OCA' \equiv \angle OD'B

.. picture:: 0037.g1.svg
   :alt: Fig. 20 — Abschlussfigur des zweiten Beweises für den Pascalschen Satz.
   :caption: **Fig. 20.** Parallelismus von BC' und B'C nach dem zweiten Beweis (Satz 21).

gilt; dann ist nach einem bekannten Satze aus der Lehre vom Kreise :g:`CBD'A' <0037.g1:( A1 C B )>` ein Kreisviereck und mithin gilt nach dem Satze von der Congruenz der Peripheriewinkel auf der nämlichen Sehne die Congruenz

.. math::

   (2^*)\quad \angle OBA' \equiv \angle OD'C.

Da :g:`CA' <0037.g1:/ C A1 />` und :g:`AC' <0037.g1:/ A C1 />` nach Voraussetzung einander parallel sind, so ist

.. math::

   (3^*)\quad \angle OCA' \equiv \angle OAC';

aus :math:`(1^*)` und :math:`(3^*)` folgern wir die Congruenz

.. math::

   \angle OD'B \equiv \angle OAC';

dann aber ist auch :g:`BAD'C' <0037.g1:B; 0037.g1:A; 0037.g1:D1; 0037.g1:C1>` ein Kreisviereck und mithin gilt nach dem Satze von den Winkeln im Kreisviereck :just:`[Euclid III.21] <euclid:iii.21>` die Congruenz

.. math::

   (4^*)\quad \angle OAD' \equiv \angle OC'B.

Da ferner nach Voraussetzung :g:`CB' <0037.g1:/ C B1 />` parallel :g:`BC' <0037.g1:/ B C1 />` ist, so haben wir auch

.. math::

   (5^*)\quad \angle OB'C \equiv \angle OC'B;

aus :math:`(4^*)` und :math:`(5^*)` folgern wir die Congruenz

.. math::

   \angle OAD' \equiv \angle OB'C;

diese endlich lehrt, dass :g:`CAD'B' <0037.g1:C; 0037.g1:A; 0037.g1:D1; 0037.g1:B1>` ein Kreisviereck ist, und mithin gilt auch die Congruenz

.. math::

   (6^*)\quad \angle OAB' \equiv \angle OD'C.

Aus :math:`(2^*)` und :math:`(6^*)` folgt

.. math::

   \angle OBA' \equiv \angle OAB'

und die Congruenz lehrt, dass :g:`BA' <0037.g1:/ B A1 />` und :g:`AB' <0037.g1:/ A B1 />` einander parallel sind, wie es der Pascalsche Satz verlangt.

Fällt :g:`D' <0037.g1:D1>` mit einem der Punkte :g:`A' <0037.g1:A1>`, :g:`B' <0037.g1:B1>`, :g:`C' <0037.g1:C1>` zusammen, so wird eine Abänderung dieses Schlussverfahrens nothwendig, die leicht ersichtlich ist.

----

.. [#f0034-1] :person:`*F. Schur* <schur>` hat einen interessanten Beweis des :person:`Pascal <pascal>`\ schen Satzes auf Grund der sämtlichen Axiome I—II, IV in den :cite:`Math. Ann. Bd. 51 <schur:1898>` veröffentlicht.
