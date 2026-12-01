# Lektion 08: Lösungen. Type Hints und Dataclasses

## Häppchen 8a

**Ü1: `price_lag_24`, `price_lag_24`, `3_lag_2.5`**
Type Hints werden zur Laufzeit nicht geprüft. Der f-String kann alles in Text umwandeln, also
laufen auch die „falschen“ Aufrufe durch. Zeile 1 und 2 sehen in der Ausgabe gleich aus,
obwohl einmal ein `int` und einmal ein `str` übergeben wurde.

**Ü2: `50.0`, `None`, `120.0`, `100.0`**
`mean_price` verspricht `-> float`, gibt bei leerer Liste aber `None` zurück: Der Hint lügt.
`not prices` ist bei einer leeren Liste `True`. In `clip_price` sagt `float | None = None`:
Der Parameter ist optional, ohne Angabe wird nicht gekappt.

## Häppchen 8b

**Ü3: `Trade(area='DE', volume=10.0, price=0.0)`, `True`, `False`**
`@dataclass` erzeugt `__init__`, eine lesbare Darstellung und einen Vergleich über die
Feldwerte. `t1` und `t2` sind gleich (`==`), aber zwei getrennte Objekte (`is`).
Ohne `@dataclass` wäre `t1 == t2` `False`.

**Ü4: `DE 48`, dann `dataclasses.FrozenInstanceError: cannot assign to field 'horizon_hours'`**
`Settings(horizon_hours=48)` überschreibt einen Default per Schlüsselwort, `area` bleibt `"DE"`.
`frozen=True` verbietet jede spätere Zuweisung. Das letzte `print` läuft nicht mehr.

**Ü5: `[10.0] []`, dann `Book(area='DE', trades=[10.0])`**
`default_factory=list` ruft für jedes neue Objekt `list()` auf. Jedes `Book` hat seine eigene
Liste, anders als beim Klassenattribut `trades = []` aus Lektion 06.
Modify: `trades: list[float] = []` wirft schon bei der Klassendefinition
`ValueError: mutable default <class 'list'> for field trades is not allowed: use default_factory`.

## Häppchen 8c

**Ü6: `2`, dann `Score(model='Lag24Model', mae=3.0, n_hours=2)`**
`score_models` baut pro Modell ein `Score`-Objekt. `MeanModel`: Mittelwert 60, Fehler 10 und 10,
MAE `10.0`. `Lag24Model.fit` lernt nichts, `predict` liefert die Spalte `price_lag_24` aus
`test`: Fehler `|50 − 52| = 2` und `|70 − 66| = 4`, MAE `3.0`. `best` nimmt mit
`min(..., key=lambda s: s.mae)` den Score mit dem kleinsten Fehler. `n_hours` ist `test.height`.
