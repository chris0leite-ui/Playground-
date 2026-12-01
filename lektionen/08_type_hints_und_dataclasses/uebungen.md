# Lektion 08: Übungen. Type Hints und Dataclasses

Für jede Übung gilt: **Erst vorhersagen, was ausgegeben wird**, dann ausführen lassen.
Lösungen in [loesungen.md](loesungen.md), Erklärungen zum Nachlesen in [README.md](README.md).

Lesestrategie für diese Lektion: **Zeile für Zeile, jeden Wert notieren.** Nicht überfliegen.

## Häppchen 8a: Type Hints

### Ü1
```python
def lag_name(col: str, lag: int) -> str:
    return f"{col}_lag_{lag}"

print(lag_name("price", 24))
print(lag_name("price", "24"))
print(lag_name(3, 2.5))
```

### Ü2
```python
def mean_price(prices: list[float]) -> float:
    if not prices:
        return None
    return sum(prices) / len(prices)

def clip_price(price: float, cap: float | None = None) -> float:
    if cap is None:
        return price
    return min(price, cap)

print(mean_price([40.0, 60.0]))
print(mean_price([]))
print(clip_price(120.0))
print(clip_price(120.0, 100.0))
```

## Häppchen 8b: Dataclasses

### Ü3
```python
from dataclasses import dataclass

@dataclass
class Trade:
    area: str
    volume: float
    price: float = 0.0

t1 = Trade("DE", 10.0)
t2 = Trade("DE", 10.0)
print(t1)
print(t1 == t2)
print(t1 is t2)
```

### Ü4
```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    area: str = "DE"
    horizon_hours: int = 24

s = Settings(horizon_hours=48)
print(s.area, s.horizon_hours)
s.horizon_hours = 24
print(s.horizon_hours)
```

### Ü5
```python
from dataclasses import dataclass, field

@dataclass
class Book:
    area: str
    trades: list[float] = field(default_factory=list)

a = Book("DE")
b = Book("FR")
a.trades.append(10.0)
print(a.trades, b.trades)
print(a)
```

## Häppchen 8c: Im Projekt

Dateien: `daforecast/report.py`, `daforecast/models/naive.py`, `daforecast/models/base.py`

### Ü6
```python
import polars as pl
from daforecast.models import Lag24Model, MeanModel
from daforecast.report import best, score_models

train = pl.DataFrame({"price": [40.0, 60.0, 80.0], "price_lag_24": [45.0, 55.0, 85.0]})
test = pl.DataFrame({"price": [50.0, 70.0], "price_lag_24": [52.0, 66.0]})

models = [MeanModel().fit(train), Lag24Model().fit(train)]
scores = score_models(models, test)
print(len(scores))
print(best(scores))
```
