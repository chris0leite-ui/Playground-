# Übungsprojekt: daforecast

Ein kleines, realistisch aufgebautes Projekt **zum Lesen**: Day-Ahead-Preisprognose für eine
Gebotszone, Stundenauflösung. Alle Daten sind synthetisch.

```
uebungsprojekt/
├── run_forecast.py          Einstiegspunkt: vergleicht die Modelle
└── daforecast/              das Paket
    ├── __init__.py
    ├── config.py            Einstellungen (Konstanten)
    ├── data.py              make_prices(): synthetische Stundenpreise
    ├── features.py          add_features(): Lag-24, Residuallast
    ├── evaluate.py          train_test_split(), mae()
    ├── report.py            Score (Dataclass), score_models(), best()
    └── models/              Unterpaket
        ├── __init__.py      sammelt die Modelle an einer Stelle
        ├── base.py          BaseModel: fit, predict, score
        └── naive.py         MeanModel, HourlyMeanModel, Lag24Model
```

Ausführen (macht Claude): `python3 uebungsprojekt/run_forecast.py`

Das Projekt wächst mit dem Lernpfad: Type Hints, Dataclasses, Lazy API, Tests kommen später dazu.
