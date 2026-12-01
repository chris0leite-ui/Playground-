# Lektion 08: Type Hints und Dataclasses

Beides ist in modernem Python-Code allgegenwärtig, besonders in KI-generiertem. Beides hilft
beim Lesen, wenn man weiß, was es verspricht und was nicht.

## Type Hints

```
def clip_price(price: float, cap: float | None = None) -> float:
```

- Nach dem Doppelpunkt steht der erwartete Typ des Parameters, nach `->` der Rückgabetyp.
- `= None` bleibt der Default (Lektion 04). Hint und Default sind zwei verschiedene Dinge.

**Python prüft Type Hints zur Laufzeit nicht.** Sie sind Dokumentation für Menschen, Editoren und
Prüfwerkzeuge wie `mypy`. Ein falscher Typ läuft durch, bis eine Operation damit scheitert.
Ein Hint kann also auch lügen: `-> float` an einer Funktion, die manchmal `None` zurückgibt.

**R-Vergleich:** R hat nichts Entsprechendes in der Sprache. Am nächsten kommt eine
Roxygen-Zeile `@param price numeric`: nützlich, aber unverbindlich.

| Hint | Bedeutung |
|---|---|
| `list[str]` | Liste von Strings |
| `dict[str, float]` | Dict mit String-Schlüsseln und Float-Werten |
| `tuple[int, int]` | Tupel aus genau zwei ints |
| `float \| None` | float oder `None` (älter: `Optional[float]`) |
| `pl.DataFrame` | ein Polars-DataFrame (sagt nichts über die Spalten) |
| `"BaseModel"` | Typname als String: Klasse wird erst später definiert |

## Dataclasses

```
@dataclass
class Trade:
    area: str
    volume: float
    price: float = 0.0
```

`@dataclass` schreibt aus den Feldern automatisch drei Methoden:

- `__init__`: `Trade("DE", 10.0)` funktioniert, ohne dass jemand `self.area = area` tippt.
- `__repr__`: `print(t)` zeigt `Trade(area='DE', volume=10.0, price=0.0)`.
- `__eq__`: `==` vergleicht die Feldwerte. Bei einer normalen Klasse vergleicht `==` die Identität.

Hier sind die Hints Pflicht: Nur Zeilen mit Hint werden zu Feldern. Geprüft werden die Typen
trotzdem nicht.

**Varianten, die man oft liest**

- `@dataclass(frozen=True)`: Objekte sind unveränderlich, Zuweisung wirft `FrozenInstanceError`.
  Typisch für Konfiguration und Ergebnisse.
- `field(default_factory=list)`: jedes Objekt bekommt seine **eigene** leere Liste. Die Lösung für
  die Falle `trades = []` aus Lektion 06. `trades: list = []` lehnt eine Dataclass von sich aus ab.

**R-Vergleich:** Eine Dataclass ist ein Datensatz mit festen, benannten Feldern, ähnlich einer
benannten Liste mit festgelegter Struktur oder einer S4-Klasse mit Slots.

## Lesestrategien

- **Hints sind Behauptungen, keine Garantien.** Im Review prüfen, ob der Code sie einhält.
- **Bei `@dataclass` nur die Felder lesen.** `__init__` muss man sich dazudenken: Reihenfolge der
  Felder = Reihenfolge der Argumente.
- **`frozen=True` gesehen?** Dann wird das Objekt nirgends verändert. Eine Sorge weniger.
- **Zeile für Zeile, jeden Wert notieren.** Besonders bei Ketten das letzte Glied beachten.
