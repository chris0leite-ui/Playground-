"""Aufteilen in Training/Test und Fehlermaße."""

from datetime import timedelta

import polars as pl

from daforecast.config import TEST_DAYS


def train_test_split(df: pl.DataFrame, test_days: int = TEST_DAYS):
    """Die letzten `test_days` Tage sind der Testzeitraum."""
    cutoff = df["delivery_start"].max() - timedelta(days=test_days)
    train = df.filter(pl.col("delivery_start") <= cutoff)
    test = df.filter(pl.col("delivery_start") > cutoff)
    return train, test


def mae(actual: pl.Series, predicted: pl.Series) -> float:
    """Mittlerer absoluter Fehler in EUR/MWh."""
    return (actual - predicted).abs().mean()
