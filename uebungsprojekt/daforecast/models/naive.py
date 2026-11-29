"""Einfache Vergleichsmodelle (Baselines)."""

import polars as pl

from ..config import TARGET
from .base import BaseModel


class MeanModel(BaseModel):
    """Sagt immer den Mittelwert des Trainingszeitraums vorher."""

    def fit(self, df):
        self.mean_ = df[TARGET].mean()
        return self

    def predict(self, df):
        return pl.Series("prediction", [self.mean_] * df.height)


class HourlyMeanModel(BaseModel):
    """Sagt den Mittelwert der jeweiligen Stunde vorher."""

    def fit(self, df):
        self.hourly_ = df.group_by("hour").agg(pl.col(TARGET).mean().alias("prediction"))
        return self

    def predict(self, df):
        return df.join(self.hourly_, on="hour", how="left")["prediction"]


class Lag24Model(BaseModel):
    """Sagt den Preis derselben Stunde vom Vortag vorher. Lernt nichts."""

    def fit(self, df):
        return self

    def predict(self, df):
        return df["price_lag_24"].alias("prediction")
