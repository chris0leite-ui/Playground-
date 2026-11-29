# Lektion 07: Übungen. Module, Imports, Pakete

Für jede Übung gilt: **Erst vorhersagen, was ausgegeben wird**, dann ausführen lassen.
Lösungen in [loesungen.md](loesungen.md), Erklärungen zum Nachlesen in [README.md](README.md).

Alle Übungen benutzen das [Übungsprojekt](../../uebungsprojekt/). Die Dateien, die man zum
Lösen braucht, stehen jeweils dabei.

## Häppchen 7a: `import` und `from … import`

Datei: `daforecast/config.py`

### Ü1
```python
import daforecast.config as cfg
from daforecast.config import AREA, FEATURES

print(cfg.AREA, AREA)
print(len(FEATURES))
print(HORIZON_HOURS)
```

### Ü2
```python
import daforecast.config as cfg
from daforecast.config import HORIZON_HOURS, FEATURES

cfg.HORIZON_HOURS = 48
FEATURES.append("wind_forecast")

print(HORIZON_HOURS, cfg.HORIZON_HOURS)
print(len(cfg.FEATURES))
```

## Häppchen 7b: Was beim Import passiert

Datei: `run_forecast.py`

### Ü3
```python
import run_forecast

print("fertig")
```

### Ü4
```python
import run_forecast
import daforecast.config

print(__name__)
print(run_forecast.__name__)
print(daforecast.config.__name__)
```

## Häppchen 7c: Pakete und `__init__.py`

Dateien: `daforecast/__init__.py`, `daforecast/models/__init__.py`

### Ü5
```python
import daforecast

print(daforecast.__version__)
print(daforecast.config.AREA)
```

### Ü6
```python
from daforecast.models import MeanModel
from daforecast.models.naive import MeanModel as M2

print(MeanModel.__module__)
print(MeanModel is M2)
```

## Häppchen 7d: Einer Aufrufkette durch die Dateien folgen

Dateien: `daforecast/models/base.py`, `daforecast/models/naive.py`, `daforecast/evaluate.py`

### Ü7
```python
import polars as pl
from daforecast.models import MeanModel

train = pl.DataFrame({"price": [40.0, 60.0, 80.0]})
test = pl.DataFrame({"price": [50.0, 70.0]})

model = MeanModel().fit(train)
print(model.score(test))
```
