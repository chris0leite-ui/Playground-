# Lektion 07: Lösungen. Module, Imports, Pakete

## Häppchen 7a

**Ü1: `DE DE`, `2`, dann `NameError: name 'HORIZON_HOURS' is not defined`**
`cfg` ist das Modul-Objekt, `cfg.AREA` ein Attribut davon. `from … import AREA, FEATURES` legt
genau diese zwei Namen an. `HORIZON_HOURS` existiert in `config`, wurde aber nicht importiert.
Erreichbar wäre es als `cfg.HORIZON_HOURS`.

**Ü2: `24 48`, dann `3`**
`cfg.HORIZON_HOURS = 48` klebt das Attribut im Modul um. Das eigene Etikett `HORIZON_HOURS`
zeigt weiter auf die `24`. `FEATURES.append(...)` dagegen verändert die eine gemeinsame Liste,
also sieht man es auch über `cfg.FEATURES`. Gleiche Regeln wie in Lektion 01.

## Häppchen 7b

**Ü3: nur `fertig`**
Beim Import läuft `run_forecast.py` von oben nach unten: Imports, `MODELS = [...]`, `def main`.
`main()` wird aber nur aufgerufen, wenn `__name__ == "__main__"` gilt, also wenn die Datei direkt
gestartet wurde. Beim Import heißt das Modul `run_forecast`.

**Ü4: `__main__`, `run_forecast`, `daforecast.config`**
Der gestartete Code heißt immer `__main__`. Importierte Module heißen wie ihr Punktpfad.

## Häppchen 7c

**Ü5: `0.1.0`, dann `AttributeError: module 'daforecast' has no attribute 'config'`**
`import daforecast` führt nur `daforecast/__init__.py` aus, und dort steht bloß `__version__`.
Das Untermodul `config` wurde von niemandem importiert. Mit `import daforecast.config` ginge es.

**Ü6: `daforecast.models.naive`, dann `True`**
`daforecast/models/__init__.py` reicht `MeanModel` aus `naive.py` weiter. Beide Importwege
liefern dasselbe Klassen-Objekt, `M2` ist nur ein zweites Etikett. `__module__` verrät, wo eine
Klasse wirklich definiert ist.

## Häppchen 7d

**Ü7: `10.0`**
`fit` (in `naive.py`) speichert `mean_ = 60.0`. `score` steht nicht in `MeanModel`, sondern in
`BaseModel` (`base.py`): `mae(df[TARGET], self.predict(df))`. `self.predict` ist wieder die von
`MeanModel` und liefert `[60.0, 60.0]`. `mae` kommt aus `evaluate.py`:
Mittel von `|50 − 60|` und `|70 − 60|` ist `10.0`. Drei Dateien für eine Zeile.
