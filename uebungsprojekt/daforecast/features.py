"""Feature Engineering mit Polars."""

import polars as pl

from daforecast import config


def add_features(df: pl.DataFrame) -> pl.DataFrame:
    """Hängt Features an und entfernt Zeilen ohne Vortageswert."""
    return df.with_columns(
        pl.col(config.TARGET).shift(config.HORIZON_HOURS).alias("price_lag_24"),
        (pl.col("load_forecast") - pl.col("wind_forecast")).alias("residual_load"),
    ).drop_nulls()
