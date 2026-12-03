:layout: book
:type: de
:language: de
:canonical_id: § 32
:breadcrumb_title: § 32
:order: 32
:folios: 0078
:page: 72
:tracks: English: index | German (1899): de | Townsend (1902): townsend | Summary: summary | Notes: notes

.. _grundlagen-de-s32:

§ 32. Das commutative Gesetz der Multiplikation im Archimedischen Zahlensystem
==============================================================================

.. rst-class:: german-source

§ 32. Das commutative Gesetz der Multiplikation im Archimedischen Zahlensystem.
-------------------------------------------------------------------------------

Die Beweise der Sätze 36 und 37 beruhen wesentlich auf gewissen gegenseitigen Beziehungen, welche für die Rechnungsregeln und Grundthatsachen der Arithmetik bestehen und deren Kenntnis auch an sich von Interesse erscheint. Wir stellen die folgenden zwei Sätze auf:

.. _grundlagen-de-thm-38:

Satz 38. *Für ein Archimedisches Zahlensystem ist das commutative Gesetz der Multiplikation eine notwendige Folge der übrigen Rechnungsgesetze; d. h., wenn ein Zahlensystem die in § 13 aufgezählten Eigenschaften 1—11, 13—17 besitzt, so folgt notwendig, dass dasselbe auch der Formel 12 genügt.*

Beweis. Zunächst bemerken wir: wenn :math:`a` eine beliebige Zahl des Zahlensystems und

.. math::

   n = 1 + 1 + \cdots + 1

eine ganze rationale positive Zahl ist, so gilt für :math:`a` und :math:`n` stets das commutative Gesetz der Multiplikation; es ist nämlich

.. math::

   an = a(1 + 1 + \cdots + 1) = a \cdot 1 + a \cdot 1 + \cdots + a \cdot 1 = a + a + \cdots + a

und ebenso

.. math::

   na = (1 + 1 + \cdots + 1)a = 1 \cdot a + 1 \cdot a + \cdots + 1 \cdot a = a + a + \cdots + a.

Es seien nun im Gegensatz zu unserer Behauptung :math:`a, b` solche zwei Zahlen des Zahlensystems, für welche das commutative Gesetz der Multiplikation nicht gültig ist. Wir dürfen dann, wie leicht ersichtlich, die Annahmen

.. math::

   a > 0, \quad b > 0, \quad ab - ba > 0

machen. Wegen der Forderung 6 in § 13 giebt es eine Zahl :math:`c \; (> 0)`, so dass

.. math::

   (a + b + 1) c = ab - ba

ist. Endlich wählen wir eine Zahl :math:`d`, die zugleich den Ungleichungen

.. math::

   d > 0, \quad d < 1, \quad d < c

genügt, und bezeichnen mit :math:`m` und :math:`n` zwei solche ganze rationale Zahlen :math:`\geqq 0`, für die

.. math::

   md < a \leqq (m + 1)d \quad \text{bez.} \quad nd < b \leqq (n + 1)d

wird. Das Vorhandensein solcher Zahlen :math:`m, n` ist eine unmittelbare Folgerung des Archimedischen Satzes (Satz 17 in § 13). Mit Rücksicht auf die Bemerkung zu Anfang dieses Beweises erhalten wir aus den letzteren Ungleichungen durch Multiplikation

.. math::

   \begin{aligned}
   ab &\leqq mnd^2 + (m + n + 1)d^2, \\
   ba &> mnd^2,
   \end{aligned}

also durch Subtraktion

.. math::

   ab - ba \leqq (m + n + 1)d^2.

Nun ist

.. math::

   md < a, \quad nd < b, \quad d < 1

und folglich

.. math::

   (m + n + 1)d < a + b + 1,

d. h.

.. math::

   ab - ba < (a + b + 1)d

oder wegen :math:`d < c`

.. math::

   ab - ba < (a + b + 1)c.

Diese Ungleichung widerspricht der Bestimmung der Zahl :math:`c`, und damit ist der Beweis für den Satz 38 erbracht.
