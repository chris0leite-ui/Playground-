"""Ergebnisse der Modelle einsammeln und vergleichen."""

from dataclasses import dataclass

import polars as pl

from daforecast.models import BaseModel


@dataclass(frozen=True)
class Score:
    """Ergebnis eines Modells auf dem Testzeitraum."""

    model: str
    mae: float
    n_hours: int


def score_models(models: list[BaseModel], test: pl.DataFrame) -> list[Score]:
    """Bewertet bereits gefittete Modelle."""
    return [Score(m.name, round(m.score(test), 2), test.height) for m in models]


def best(scores: list[Score]) -> Score:
    """Das Modell mit dem kleinsten Fehler."""
    return min(scores, key=lambda s: s.mae)
