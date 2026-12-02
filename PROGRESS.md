# Fortschritt

_Gedächtnis zwischen den Sessions. Claude aktualisiert diese Datei am Ende jeder Session._

## Aktueller Stand

- **Lektion:** 08 Type Hints und Dataclasses (Phase 2), am Übungsprojekt `uebungsprojekt/daforecast`
- **Erledigt:** Einstufung (Ü1–Ü9)
- **Erledigt in Lektion 01:** Häppchen 1a (Ü1–Ü3 + Modify), 1b (Ü4–Ü7 + Transfer), 1c (Ü8–Ü10 + 2× Modify), 1d (Ü11–Ü13 + Modify), 1e (Ü14–Ü15 + Modify + Transfer), 1f (Ü16–Ü18). **Lektion 01 abgeschlossen.**
- **Erledigt in Lektion 02:** 2a (Ü1–Ü3 + Modify), 2b (Ü4–Ü6), 2c (Ü7–Ü8 + Modify), 2d (Ü9–Ü11), 2e (Ü12–Ü14 + Modify), 2f (Ü15–Ü16). **Lektion 02 abgeschlossen.**
- **Erledigt in Lektion 03:** 3a (Ü1–Ü4 + Modify). **Lektion 03 abgeschlossen.**
- **Erledigt in Lektion 04:** 4a (Ü1–Ü3 + Modify), 4b (Ü4–Ü5 + Modify), 4c (Ü6–Ü8 + Modify + Transfer), 4d (Ü9–Ü10 + Modify). **Lektion 04 und Phase 1 abgeschlossen.**
- **Erledigt in Lektion 06:** 6a (Ü1–Ü2 + Modify), 6b (Ü3–Ü5 + Modify), 6c (Ü6 + Modify), 6d (Ü7–Ü8). **Lektion 06 abgeschlossen.**
- **Erledigt in Lektion 07:** 7a (Ü1–Ü2 + Modify), 7b (Ü3–Ü4 + Modify), 7c (Ü5–Ü6 + Modify), 7d (Ü7). **Lektion 07 abgeschlossen.**
- **Erledigt in Lektion 08:** 8a (Ü1–Ü2 + Modify).
- **Nächstes Häppchen:** 8b (Ü3–Ü5: Dataclasses, Modify zu Ü5 steht in den Lösungen), 8c (Ü6: `report.py` im Projekt).
- **Tempo (vereinbart 2026-11-25):** 03 auf ein Häppchen straffen, 05 nicht als eigene Lektion, sondern in andere Lektionen einstreuen; 04 gründlich. Phase 2 am 2026-11-27 erreicht. Bis zu 5 Karten pro Session (vereinbart 2026-11-27).

### Tempo nach Einstufung

Muster: Struktur lesen klappt gut (Comprehension, Klasse, Polars). Alle Fehler kommen aus dem R-Denkmodell.

| Lektion | Tempo | Grund |
|---|---|---|
| 01 Namen und Objekte | **gründlich** | Ü2 und Ü8 falsch: Referenzsemantik unbekannt |
| 02 Datenstrukturen | **gründlich bei R-Fallen** | Ü1 (negative Indizes, Slices), Ü6 (Liste ≠ Vektor) |
| 03 Comprehensions | zügig | Ü4 auf Anhieb richtig |
| 04 Funktionen | mittel | Ü5: Positionsargumente; Defaults kommen schon in 01 |
| 06 Klassen | zügig bei Grundlagen | Ü7 inkl. `self` und Verkettung richtig |
| Phase 3 Polars | zügig | Ü9: dplyr-Wissen überträgt sich sehr gut |

## Wiederholungskarten

Box 1 = täglich · Box 2 = alle 3 Tage · Box 3 = wöchentlich

| Frage | Box | fällig |
|---|---|---|
| `x = [10, 20, 30, 40, 50]`: Was liefert `x[1:3]`? Begründe die Anzahl der Elemente. | 3 | 2026-12-05 |
| `a = [1, 2, 3]`, `b = a`, `b.append(4)`: Was ist `a`? | 2 | 2026-11-30 |
| Was gibt `d.get("x", "fehlt")` zurück, wenn `"x"` nicht im dict ist? Und `d["x"]`? | 2 | 2026-11-30 |
| Was ergibt `[1, 2, 3] * 2` in Python? Wie bekommt man `[2, 4, 6]`? | 3 | 2026-12-05 |
| `def scale(x, factor=2, offset=0)`: Welcher Parameter bekommt die `10` bei `scale(3, 10)`? | 3 | 2026-12-05 |
| Warum braucht `df.group_by(...).agg(...)` in Polars oft ein `.sort(...)` danach? | 2 | 2026-11-30 |
| Funktion oder Methode: Was ist der Unterschied, woran erkennt man es beim Lesen? | 2 | 2026-11-29 |
| `x = 10`, `y = x`, `y = y + 1`: Was ist `x`? Warum anders als bei `b.append(4)`? | 2 | 2026-11-30 |
| Bei Listen: Was ist der Unterschied zwischen `a = a + [3]` und `a += [3]`? Und bei Zahlen? | 3 | 2026-12-05 |
| Eine Funktion endet. Was verschwindet: der lokale Name, das Objekt, oder beides? | 2 | 2026-11-30 |
| `t = ("a", [1])`: Was passiert bei `t[1].append(2)`, was bei `t[0] = "b"`? | 2 | 2026-11-30 |
| `sorted(x)` vs. `x.sort()`: Was verändert sich, was wird jeweils zurückgegeben? | 2 | 2026-12-02 |
| `name.strip()` steht allein in einer Zeile. Was passiert mit `name`, und warum? | 3 | 2026-12-06 |
| Warum schreibt man `def f(x, history=None)` statt `history=[]`? Wann wird der Default erzeugt? | 2 | 2026-11-29 |
| Kann eine Funktion ein übergebenes Objekt außen sichtbar verändern? Und in R? | 2 | 2026-11-29 |
| `grid2 = grid.copy()`, dann `grid2["lr"].append(0.1)`: Ändert sich `grid`? Und bei `grid2["lr"] = [0.1]`? | 3 | 2026-12-06 |
| Was macht `df.with_columns(...)` allein in einer Zeile mit `df`? Was gibt es zurück? | 1 | 2026-11-29 |
| `prices = [52.1, 48.3, 61.0]`: Was liefern `prices[1:10]`, `prices[10]` und `prices[5:10]`? | 2 | 2026-12-02 |
| `prices = [50.0, 40.0]`: Was ergeben `prices + 5` und `prices > 45`? Wie filtert man stattdessen? | 2 | 2026-12-02 |
| `d = {"wind": 12.4}`: Was liefert `for k in d`? Was ergeben `"wind" in d` und `12.4 in d`? | 1 | 2026-11-30 |
| `zip([17, 18, 19], [89.5, 95.0])`: Was passiert mit der 19? Was würde R tun? Wie erzwingt man gleiche Längen? | 1 | 2026-11-30 |
| `df = pl.DataFrame({"price": [50.0, 40.0]})`, `s = df["price"]`: Was ergeben `s + 5`, `s.to_list() + [5]` und `s.to_list() + 5`? | 1 | 2026-11-30 |
| `[... for h in hours for q in qs]` vs. `[... for h, q in zip(hours, qs)]`: Was liefern die beiden? | 2 | 2026-12-02 |
| `def make_feature(col, lag=1)`; davor `print("start")`, dann `make_feature(lag=4, "price")`: In Python erlaubt? In R? Erscheint `start`? Welche Regel gilt für die Reihenfolge? | 2 | 2026-12-03 |
| `SyntaxError` vs. `TypeError`: Wann wird welcher bemerkt, und woran erkennt man ihn? | 2 | 2026-12-03 |
| `def show_price(x): print(x * 2)` (kein `return`), dann `r = show_price(30.0)`: Was erscheint auf dem Bildschirm, was steht danach in `r`? | 2 | 2026-12-03 |
| `def f(*a, **k)`, Aufruf `f(*[1, 2], **{"lag": 4})`: Was bewirken die Sterne jeweils? Typ und Inhalt von `a` und `k`? | 2 | 2026-12-05 |
| `train("lgbm", **{"max_depth": 5})`: Was passiert ohne und was mit `**kwargs` in der Definition von `train`? | 1 | 2026-11-28 |
| `def double(x): return x * 2`; `f = double` vs. `g = double(4)`: Was steht jeweils in `f` und `g`? | 2 | 2026-12-05 |
| `d = {"wind": 12.4, "pv": 3.1}`: Was liefern `sorted(d, key=lambda k: d[k])` und `sorted(d.items(), key=lambda kv: kv[1])`? Typ des Ergebnisses und der Elemente? | 1 | 2026-12-03 |
| `p2 = p1`, dann `p2.volume = 0.0`: Was ist `p1.volume`? Braucht man dafür eine Methode? | 2 | 2026-12-05 |
| `p1 = Position("DE", 10.0)`, `p2 = Position("DE", 10.0)` (eigene Klasse, nur `__init__`): Was ergibt `p1 == p2`, und warum? | 1 | 2026-12-01 |
| `class Book: trades = []` (im Klassenkörper) und `self.trades.append(...)`: Was passiert bei zwei Objekten? Wie richtig? | 2 | 2026-12-05 |
| Eine Methode der Elternklasse ruft `self.mean()` auf. Welche `mean` läuft bei einem Objekt der Unterklasse? | 1 | 2026-11-29 |
| `[self.mean_] * 3` mit `mean_ = 60.0`: Was kommt heraus? | 1 | 2026-11-30 |
| Was fragt `==`, was fragt `is`? Wofür benutzt man `is` in der Praxis fast ausschließlich? | 2 | 2026-12-03 |
| `from daforecast.config import FEATURES` (Liste mit 2 Einträgen), `import daforecast.config as cfg`, dann `FEATURES.append("x")`: Was ist `len(cfg.FEATURES)`? Kopiert `from … import`? | 1 | 2026-11-30 |
| Eine Datei endet mit `if __name__ == "__main__": main()`. Was passiert bei `python datei.py`, was bei `import datei`? Welchen Wert hat `__name__` jeweils? | 1 | 2026-11-30 |
| `daforecast/__init__.py` enthält nur `__version__`. Was liefert `import daforecast` gefolgt von `daforecast.config.AREA`? Was führt `import paket` aus? | 1 | 2026-12-01 |
| `from daforecast.models import MeanModel` funktioniert, obwohl die Klasse in `models/naive.py` steht. Wie kommt das, und wo sieht man beim Lesen nach? | 1 | 2026-12-01 |
| `from ..config import TARGET` in `base.py`: Wie viel von `config.py` wird ausgeführt? Welche Namen gibt es danach in `base.py`? | 1 | 2026-12-01 |
| `BaseModel.score` (in `base.py`) ist `return mae(df[TARGET], self.predict(df))`. Aufruf `MeanModel().fit(train).score(test)`: Durch welche Dateien läuft das, und welche `predict` wird benutzt? | 1 | 2026-12-02 |
| `def lag_name(col: str, lag: int) -> str: return f"{col}_lag_{lag}"`: Was passiert bei `lag_name("price", "24")`? Wer prüft Type Hints? | 1 | 2026-12-03 |
| Was bedeutet `cap: float \| None = None` in einer Funktionsdefinition (Hint und Default getrennt erklären)? Was prüft `if not prices:` bei einer Liste? | 1 | 2026-12-03 |
| Was ergeben `5000 / 1000`, `5000 // 1000` und `"5000" / 1000` in Python? | 1 | 2026-12-03 |

## Stolpersteine

_Wo eine Vorhersage danebenlag. Daraus werden Wiederholungskarten._

- **2026-12-02, L08 8a Modify:** `5000 / 1000` als `5` erwartet. Richtig: `5.0`, `/` liefert immer einen Float (`//` wäre ganzzahlig). Ob `str / int` definiert ist, war offen: `TypeError`.
- **2026-12-02, L08 Ü1:** Bei falschem Argumenttyp (`lag: int`, übergeben `"24"`) `TypeError` erwartet. Richtig: Type Hints werden zur Laufzeit nicht geprüft, der Code läuft durch. `float | None` und `if not prices` waren unbekannt, aber richtig erschlossen.
- **2026-12-02, Karte:** `sorted(d, key=...)` als sortiertes Dict erwartet. Richtig: `sorted` gibt immer eine Liste zurück, hier der Schlüssel; mit `d.items()` eine Liste von Tupeln. Sortierlogik (nach Wert, aufsteigend) war richtig.
- **2026-12-01, L07 Ü7:** `20.0` statt `10.0`: MAE als Summe statt Mittel der Absolutfehler gerechnet (`.mean()` am Ende übersehen). Aufrufkette nur bis `base.py` verfolgt; `mae` in `evaluate.py` und der Rücksprung zu `predict` in `naive.py` fehlten.
- **2026-11-30, Karte:** `p1 == p2` bei zwei gleich befüllten Objekten einer eigenen Klasse als `True` erwartet (unsicher). Richtig: `False`, ohne `__eq__` vergleicht `==` die Identität.
- **2026-11-30, L07 7c Modify:** Erwartet, dass `from ..config import TARGET` nur `TARGET` lädt und `daforecast.config` weiter fehlt. Richtig: Das Modul wird immer ganz ausgeführt und hängt danach am Paket; `from` bestimmt nur, welche Namen beim Importierenden landen.
- **2026-11-30, L07 Ü5:** `import daforecast` und dann `daforecast.config.AREA` als `DE` geraten. Richtig: `AttributeError`, `import paket` führt nur `__init__.py` aus, Untermodule sind nicht automatisch da.
- **2026-11-30, L07 Ü6:** `MeanModel.__module__` als `daforecast.models` geraten (Importweg statt Definitionsort). Richtig: `daforecast.models.naive`.
- **2026-11-29, L07 Ü3:** `if __name__ == "__main__":` unbekannt, keine Vorhersage möglich. Nach Erklärung Ü4 fast richtig (`main` statt `__main__`, Punktpfad als zweite Möglichkeit genannt).
- **2026-11-29, L07 Ü2:** `len(cfg.FEATURES)` nach `FEATURES.append(...)` als 2 geraten. Unklar war, ob `from … import` kopiert. Richtig: zweites Etikett am selben Objekt, also 3. Die entscheidende Frage hat er selbst gestellt.
- **2026-11-29, Karte:** `s + 5` bei einer Polars-Series als Fehler erwartet. Karte war unklar gestellt (ohne Daten, `df` als leer mit nur dem Spaltennamen gelesen), daher nicht gewertet; Karte um Beispieldaten ergänzt.
- **2026-11-29, Karte:** `zip(..., strict=True)` nicht genannt.
- **2026-11-19, Ü1:** `x[-1]` als „alle außer dem ersten“ gelesen (R-Semantik). In Python ist es das letzte Element.
- **2026-11-19, Ü1:** `x[1:3]` als „Elemente 2 bis 4“ gelesen. Richtig: Position 1 und 2, das Ende ist exklusiv.
- **2026-11-19, Ü2:** `b = a` als Kopie verstanden (R: copy-on-modify). → Kernthema von Lektion 01.
- **2026-11-19, Ü3:** zweites Argument von `.get()` unbekannt (geraten: „leer“).
- **2026-11-19, Ü5:** `scale(3, 10)` → 16 statt 30. Zweites Positionsargument `offset` statt `factor` zugeordnet.
- **2026-11-19, Ü6:** `[1, 2, 3] * 2` als vektorisierte Multiplikation gelesen (R-Vektor). Liste wird aber wiederholt.
- **2026-11-19, Ü8:** Veränderlicher Default `bucket=[]`: erwartet `['a']`, `['b']`, tatsächlich `['a']`, `['a', 'b']`. → Lektion 01, Häppchen 1d.
- **2026-11-19, L01 Ü2:** `11 11` erwartet. `y = x` richtig als Referenz erkannt, aber `y = y + 1` als Änderung des gemeinsamen Objekts gelesen. Tatsächlich: neues Objekt, Etikett umgeklebt.
- **2026-11-19, L01 Ü5:** `a += [3]` wie `a = a + [3]` erwartet. Richtig geraten, aber nur wegen suggestiver Frage. Bei Listen ist `+=` in-place.
- **2026-11-19, L01 Ü6:** Tupel als komplett unveränderlich angenommen. Die Liste darin bleibt aber veränderbar.
- **2026-11-19, L01 Ü7:** Erwartet, dass die verbotene Änderung still ignoriert wird. Python wirft einen `TypeError`.
- **2026-11-29, L06 Ü7:** `[self.mean_] * n` als Multiplikation (180.0) gelesen. Richtig: Liste wiederholt, `[60.0, 60.0, 60.0]`. Alter Stolperstein `[1, 2, 3] * 2` im neuen Kontext.
- **2026-11-29, Karte:** `["DE","FR"] == ["FR","DE"]` als `True` (wie Set) und R als `TRUE TRUE` erwartet. Richtig: `False` bzw. `FALSE FALSE`.
- **2026-11-29, Karte:** `12.4 in d` als Fehler erwartet („Schlüssel müssen Strings sein“). Richtig: `False`; Schlüssel können auch Zahlen sein.
- **2026-11-28, Karte:** Erneut `df.with_columns(...)` als in-place mit Rückgabe `None` gelesen. Polars-Regel sitzt noch nicht: „Polars verhält sich wie Strings.“
- **2026-11-27, L06 Ü5:** Klassenattribut `trades = []` als eigene Liste pro Objekt gelesen. Richtig: eine geteilte Liste (wie `history=[]`).
- **2026-11-27, L06 Ü2:** `p2.volume = 0.0` nach `p2 = p1` als Umkleben ohne Wirkung auf `p1` gelesen. Richtig: Das Attribut hängt am gemeinsamen Objekt, also ändert sich `p1` mit. Dachte, Attribute ändern brauche eine Methode.
- **2026-11-27, L04 Ü6:** `*volumes` als Liste erwartet. Richtig: Tupel.
- **2026-11-27, L04 Ü4:** `None` richtig, aber das `print` innerhalb der Funktion (`60.0`) übersehen.
- **2026-11-27, L04 Ü2:** `make_feature(lag=4, "price")` nach R-Logik als gültig gelesen. Richtig: `SyntaxError`, und auch die Zeile davor läuft nicht.
- **2026-11-27, L04 Ü3:** Fehlendes Pflichtargument als `SyntaxError` erwartet. Richtig: `TypeError` zur Laufzeit.
- **2026-11-26, L03 Ü3:** Zwei `for` in einer Comprehension parallel gelesen (wie `zip`). Richtig: verschachtelt, alle Kombinationen.
- **2026-11-26, L02 Ü15:** `+ [5]` als `+ 5` gelesen und Fehler erwartet. Typ beider Seiten von `+` prüfen.
- **2026-11-26, L02 Ü14:** Bei `zip` mit ungleich langen Listen Recycling (R) oder leeren Partner vermutet. Richtig: Ende wird still abgeschnitten.
- **2026-11-25, L02 Ü10:** `temp` übersehen, zweite Differenzmenge als leer erwartet (Flüchtigkeitsfehler).
- **2026-11-25, L02 Ü11:** `==` bei Listen unbekannt (Fehler oder Unique-Vergleich geraten). Richtig: elementweise in Reihenfolge, ein einziges `False`.
- **2026-11-25, L02 Ü7/Ü8:** Schleife über Dict als Schleife über Werte erwartet, `12.4 in d` als Fehler. Richtig: beides betrifft nur die Schlüssel (`False`, kein Fehler).
- **2026-11-25, Karte:** `b = scores.sort()` als sortierte Liste erwartet. Richtig: `None`.
- **2026-11-25, L02 Ü4:** `prices + 5` als elementweise Addition erwartet (R-Vektor). Richtig: `TypeError`.
- **2026-11-25, L02 Ü6:** `prices > 45` nach R-Logik erwartet, Fehler nur wegen suggestiver Frage geraten.
- **2026-11-25, L02 Ü3:** `prices[1:10]` bei 3 Elementen als „Element 2, 3 und 4“ gelesen. Listenlänge übersehen.
- **2026-11-25, L02 Modify:** Leerer Slice als `None` vermutet. Richtig: `[]`, ein Slice gibt immer eine Liste zurück.
- **2026-11-22, Karte:** `d["x"]` bei fehlendem Schlüssel als `None` geraten. Richtig: `KeyError`. `None` liefert nur `d.get("x")`.
- **2026-11-22, L01 Ü16/Ü17:** `with_columns` als in-place angenommen, daher `None` für `df2` erwartet. Logik folgerichtig, Prämisse falsch: Polars gibt immer Neues zurück.
- **2026-11-22, L01 Ü16:** `df.columns` als Ausgabe des DataFrames gelesen. Es liefert nur die Spaltennamen.
- **2026-11-20, L01 Ü15:** `.copy()` bei verschachteltem Dict als vollständige Kopie erwartet. Flache Kopie: innere Listen bleiben gemeinsam.
- **2026-11-20, L01 Ü8/Ü9:** Genau vertauscht: `sorted()` als in-place, `.sort()` als Rückgabe gelesen. `None` als Rückgabe unbekannt.
- **2026-11-20, L01 Ü10:** `name.strip()` ohne Zuweisung als in-place erwartet. Strings sind unveränderlich, Rückgabe verfällt.
- **2026-11-19, Ü8:** `add_item` als „Methode“ bezeichnet. Es ist eine Funktion. Methode = Funktion an einem Objekt, `obj.methode()`.

## Beobachtungen

- Data Science Team Lead, R-Hintergrund, Grundkenntnisse in Python.
- Berufsfeld: kurzfristiger Stromhandel. Abschlussprojekt in dieser Domäne (Phase 5).
- Stack: Polars. PyTorch bewusst gestrichen.
- Code läuft nur über Claude. Übt täglich ein bisschen, ohne festen Plan.
- `x[1]` → 20 richtig: 0-basierte Indizes sind bekannt. Negative Indizes und Slices noch R-geprägt.
- Referenzsemantik (`b = a`) noch unbekannt. Lektion 01 gründlich durchgehen.
- Rät offen und sagt, wenn es geraten ist. Gut so, weiter ermutigen.
- List Comprehension (Ü4) auf Anhieb richtig gelesen.
- Denkt mathematisch („affin lineare Funktion“). Mathematische Analogien nutzen.
- Möchte bei Auflösungen die Aufgabe noch einmal sehen.
- Merkt suggestive Fragen sofort. Hinweise neutral formulieren.
- Fragt von sich aus nach Gültigkeitsbereichen („features lebt nur in der Funktion“). Namen lokal, Objekte nicht: in 1d vertiefen.
- Karten-Antworten oft nur zur Hälfte (R-Teil, Zahlen-Teil fehlten). Bei Karten auf alle Teilfragen achten.
- Flüchtigkeitsfehler beim Durchgehen von Werten (L02 Ü6 `50.0`, Ü10 `temp`). Lesestrategie „jedes Element abhaken“ betonen.
- Möchte bald zu Software-Design und komplexeren Fällen kommen.
- Keine Ankündigungen wie „zwei der drei Fallen“: verrät, dass noch eine kommt (L02 Ü6).
- Kartentexte dürfen die Antwort nicht verraten (alte Karte „warum genau zwei Elemente“ umformuliert).
- Karten müssen ohne Kontext lösbar sein: Beispieldaten immer in die Karte schreiben (Rückmeldung 2026-11-29).
- Will rigoroses, aufmerksames Lesen einüben (2026-12-01): übt unterwegs und überfliegt dann. Bei mehrzeiligen Übungen eine Spur einfordern (Wert jeder Zeile notieren), letztes Glied einer Kette beachten.
- Antwortet oft per Spracheingabe: Bezeichner und Groß-/Kleinschreibung großzügig lesen.
- Sagt „b zeigt auf a“. Präziser: Namen zeigen immer auf Objekte, nie auf andere Namen. Darauf achten.

## Sessionlog

| Datum | Was | Notizen |
|---|---|---|
| 2026-11-19 | Repo neu aufgesetzt, Lernpfad festgelegt | Polars-Fokus, täglich kurz |
| 2026-11-19 | PyTorch gestrichen, Phase 5 Stromhandel ergänzt, `main` angelegt | |
| 2026-11-19 | Einstufung Block A: Ü1 und Ü3 teilweise richtig, Ü2 falsch | R-Fallen bei `x[-1]`, Slices, `b = a` |
| 2026-11-19 | Einstufung Block B: Ü4 richtig, Ü5 zwei von drei, Ü6 falsch | Positionsargumente, Liste ≠ Vektor |
| 2026-11-19 | Einstufung Block C: Ü7 und Ü9 richtig, Ü8 falsch. Einstufung abgeschlossen | Tempo festgelegt, siehe oben |
| 2026-11-19 | Lernstand auf den Standard-Branch übertragen (Spiel-Branch überschrieben) | Neue Sessions starten jetzt direkt hier |
| 2026-11-19 | Lektion 01 gestartet, 1a: Ü1 richtig, Ü2 falsch (`11 11`) | Zuweisung vs. Veränderung |
| 2026-11-19 | 1a Modify (`b = [9, 9]`): richtig | Regel „Zuweisung klebt um“ sitzt |
| 2026-11-19 | 1a Ü3 (`==` vs. `is`): richtig, sehr klar begründet. Häppchen 1a abgeschlossen | Etiketten-Modell sitzt |
| 2026-11-19 | 1b Ü4 richtig (sauber begründet), Ü5 geraten | `+=` bei Listen in-place |
| 2026-11-19 | 1b Transfer (`BASE_FEATURES += extra`): richtig, mit guter Frage zu lokalen Namen | Namen lokal, Objekte nicht |
| 2026-11-19 | 1b Ü6–Ü7 falsch (Tupel). Häppchen 1b abgeschlossen | Unveränderlich = Plätze fest, Inhalt evtl. veränderbar |
| 2026-11-20 | Karten: 3 von 3 richtig (Box 2). 1c Ü8/Ü9 vertauscht, Modify `scores = scores.sort()` richtig | in-place-Methode gibt `None` zurück |
| 2026-11-20 | 1c Ü10 falsch (`strip` ohne Zuweisung), Modify Verkettung richtig. Häppchen 1c abgeschlossen | Strings unveränderlich; Transfer: Polars gibt immer Neues zurück |
| 2026-11-20 | 1d Ü11–Ü13 und Modify (`history=None`) alles richtig. Häppchen 1d abgeschlossen | Einstufungs-Stolperstein Ü8 behoben; Scope vs. Veränderung präzisiert |
| 2026-11-20 | Ab jetzt nur noch auf den Standard-Branch pushen | Wunsch des Lernenden |
| 2026-11-20 | 1e Ü14 richtig, Ü15 halb (flache Kopie), Modify richtig. Häppchen 1e abgeschlossen | Transfer: `base_config.copy()` in Experiment-Schleifen |
| 2026-11-22 | 1f Ü16/Ü17 falsch (in-place angenommen), Ü18 richtig. **Lektion 01 abgeschlossen** | Polars verändert nie in-place |
| 2026-11-22 | Karten: Slice und Positionsargument richtig (Box 2), `d["x"]` falsch (Box 1) | `KeyError` vs. `.get()` |
| 2026-11-22 | Lektion 02 geschrieben (6 Häppchen, 16 Übungen) | Slices, Liste ≠ Vektor, dict, set, Auspacken, Polars-Series |
| 2026-11-25 | 2a Ü1–Ü2 richtig, Ü3 halb (Listenlänge), Modify halb (`None` statt `[]`). Häppchen 2a abgeschlossen | Karten heute übersprungen (Session lief schon) |
| 2026-11-25 | Karten: `strip`, flache Kopie richtig (Box 2), `.sort()`-Rückgabe falsch. 2b: Ü4 halb, Ü5 richtig, Ü6 halb. Häppchen 2b abgeschlossen | Liste + Zahl und Liste > Zahl sind Fehler |
| 2026-11-25 | 2c Ü7/Ü8 falsch (Werte statt Schlüssel), Modify richtig. Häppchen 2c abgeschlossen | Dict wird über Schlüssel angesprochen |
| 2026-11-25 | 2d Ü9 richtig, Ü10 halb (`temp` übersehen), Ü11 halb (Listenvergleich). Häppchen 2d abgeschlossen | Tempo-Vorschlag gemacht, Antwort offen |
| 2026-11-25 | Tempo vereinbart: Phase 1 straffen. Karte zur Mengendifferenz auf Wunsch gestrichen | |
| 2026-11-26 | 2e Ü12, Ü13 und Modify (`return a, b` = Tupel) richtig, Ü14 halb (zip schneidet ab). Häppchen 2e abgeschlossen | `strict=True` |
| 2026-11-26 | Karten: `history=None`, Funktion verändert Objekt (data.table erwähnt), Funktion vs. Methode richtig (Box 2) | |
| 2026-11-26 | 2f Ü15 halb (`+ [5]` übersehen), Ü16 richtig. **Lektion 02 abgeschlossen** | Series vs. Liste bei `+` |
| 2026-11-26 | Lektion 03 geschrieben (ein Häppchen, 4 Übungen) | Filter vs. Ersetzen, dict-Comprehension, zwei `for`, Generator |
| 2026-11-27 | 3a Ü1, Ü2, Ü4 richtig, Ü3 falsch (zwei `for` als `zip` gelesen), Modify richtig. **Lektion 03 abgeschlossen** | Dict-Comprehension ohne Vorwissen richtig gelesen |
| 2026-11-27 | Lektion 04 geschrieben (4 Häppchen, 10 Übungen) | Argumente, return vs. print, *args/**kwargs, Funktionen als Werte |
| 2026-11-27 | Karten: `y = y + 1`, Funktionsende, Tupel richtig (Box 2). Ab jetzt bis zu 5 Karten pro Session | Kartenstau (20 fällig) |
| 2026-11-27 | 4a Ü1 richtig, Ü2 falsch (R-Logik), Ü3 halb (Fehlertyp), Modify richtig und sauber begründet. Häppchen 4a abgeschlossen | SyntaxError vs. TypeError |
| 2026-11-27 | 4b Ü4 halb (`print` in Funktion übersehen), Ü5 und Modify richtig. Häppchen 4b abgeschlossen | return vs. print, Notebook-Falle |
| 2026-11-27 | 4c Ü6 halb (Liste statt Tupel), Ü7, Ü8 und Modify richtig. Häppchen 4c abgeschlossen | `**kwargs` schluckt falsche Namen |
| 2026-11-27 | 4d Ü9 richtig, Ü10 richtig (unsicher), Modify richtig. **Lektion 04 und Phase 1 abgeschlossen** | `.items()` als Tupel-Paare geklärt |
| 2026-11-27 | Lektion 06 geschrieben (4 Häppchen, 8 Übungen) | self, Methoden, Klassenattribut-Falle, Vererbung, fit/predict |
| 2026-11-27 | 6a Ü1 richtig, Ü2 falsch (Attribut am gemeinsamen Objekt), Modify richtig. Häppchen 6a abgeschlossen | `==` bei eigenen Klassen = Identität |
| 2026-11-27 | Karten: `b.append`, `group_by`-Sortierung, `d.get` richtig (Box 2); `==`/`is` halb (Box 1); `x[-1]` auf Wunsch gestrichen (R-Teil noch verwechselt) | |
| 2026-11-27 | 6b Ü3, Ü4 richtig, Ü5 falsch (Klassenattribut geteilt), Modify richtig. Häppchen 6b abgeschlossen | Traceback mit zwei Ebenen gelesen |
| 2026-11-28 | Karten: 4 von 5 richtig (Box 3), `with_columns` erneut falsch (Box 1) | Polars in-place-Irrtum wiederholt |
| 2026-11-28 | 6c Ü6 und Modify (`super().describe()`) richtig. Häppchen 6c abgeschlossen | Vererbung sitzt |
| 2026-11-29 | Karten: Listen-Operatoren, Slices, `sorted` richtig (Box 2); Listenvergleich und `in` bei Dict falsch (Box 1) | |
| 2026-11-29 | Karte Listenvergleich auf Wunsch gelöscht. 6d Ü7 falsch (Liste * n), Ü8 richtig. **Lektion 06 abgeschlossen** | fit/predict-Muster |
| 2026-11-29 | Übungsprojekt `daforecast` angelegt, Lektion 07 geschrieben (4 Häppchen, 7 Übungen) | `tools/snippet.py` setzt `PYTHONPATH` auf das Projekt |
| 2026-11-29 | Karten: `strip`, flache Kopie (Box 3), zwei `for` (Box 2) richtig; `zip` halb (`strict=True` fehlte), Series `+ 5` falsch (Box 1) | Series = Vektor, Liste nicht |
| 2026-11-29 | 7a Ü1 richtig (sauber begründet), Ü2 halb (`24 48` richtig, Listenlänge geraten) | `from … import` = zweites Etikett, keine Kopie |
| 2026-11-29 | 7a Modify (`FEATURES = FEATURES + [...]`) richtig und sauber begründet. Häppchen 7a abgeschlossen | Umkleben vs. Verändern auf Module übertragen |
| 2026-11-29 | 7b Ü3 nicht vorhergesagt (Muster unbekannt), Ü4 im Kern richtig. Modify gestellt | Import führt Datei einmal aus; `__main__` |
| 2026-11-29 | 7b Modify (`main()` ohne `if`) richtig. Häppchen 7b abgeschlossen | Import mit Nebenwirkung |
| 2026-11-30 | 7c Ü5 halb (`AttributeError` nicht erwartet), Ü6 halb (`__module__` = Definitionsort). Modify gestellt. Karten vom 30.11. noch nicht abgefragt (Session lief über Mitternacht) | `__init__.py` reicht Namen weiter |
| 2026-11-30 | 7c Modify falsch, aber folgerichtig gedacht. Häppchen 7c abgeschlossen | Laden (ganzes Modul) vs. Binden (nur genannte Namen) |
| 2026-11-30 | Karten: `print` ohne `return`, Argumentreihenfolge, `==`/`is`, Fehlertypen richtig (Box 2); `==` bei eigener Klasse falsch (Box 1). Karten um Beispielcode ergänzt | Antwortet per Spracheingabe, Tippfehler großzügig lesen |
| 2026-12-01 | 7d Ü7 halb (Kette bis `base.py` richtig, `.mean()` übersehen: 20 statt 10). **Lektion 07 abgeschlossen** | Karten vom 01.12. noch nicht abgefragt |
| 2026-12-01 | Lektion 08 geschrieben (3 Häppchen, 6 Übungen), Projekt um `report.py` (Dataclass `Score`) erweitert | Wunsch: aufmerksames Lesen üben |
| 2026-12-02 | Karten: Klassenattribut, Sterne, `f = double`, Attribut am gemeinsamen Objekt richtig (Box 2); `sorted` auf Dict falsch (Box 1) | Rückgabetyp von `sorted` |
| 2026-12-02 | 8a Ü1 falsch (Hints als Laufzeitprüfung gelesen), Ü2 richtig. Modify gestellt | Spur-Format erklärt |
| 2026-12-02 | 8a Modify halb (`5` statt `5.0`, Fehler als Möglichkeit genannt). Häppchen 8a abgeschlossen | Fehler kommt aus der Operation, nicht aus dem Hint |
