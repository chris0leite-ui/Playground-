"""Gemeinsame Schnittstelle aller Modelle: fit, predict, score."""

import polars as pl

from ..config import TARGET
from ..evaluate import mae


class BaseModel:
    def fit(self, df: pl.DataFrame) -> "BaseModel":
        raise NotImplementedError

    def predict(self, df: pl.DataFrame) -> pl.Series:
        raise NotImplementedError

    def score(self, df: pl.DataFrame) -> float:
        return mae(df[TARGET], self.predict(df))

    @property
    def name(self) -> str:
        return type(self).__name__
