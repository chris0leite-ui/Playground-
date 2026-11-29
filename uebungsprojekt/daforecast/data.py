"""Erzeugt synthetische Stundenpreise. Keine echten Marktdaten."""

import math
import random
from datetime import datetime, timedelta

import polars as pl

from daforecast.config import N_DAYS, SEED


def make_prices(n_days: int = N_DAYS, seed: int = SEED) -> pl.DataFrame:
    """Eine Zeile pro Lieferstunde: Preis, Wind- und Lastprognose."""
    rng = random.Random(seed)
    start = datetime(2026, 1, 5)
    rows = []
    for i in range(n_days * 24):
        ts = start + timedelta(hours=i)
        load = 55.0 + 12.0 * math.sin((ts.hour - 6) / 24 * 2 * math.pi) + rng.gauss(0, 2)
        wind = max(0.0, 15.0 + rng.gauss(0, 8))
        price = 20.0 + 1.8 * (load - wind) + rng.gauss(0, 5)
        rows.append(
            {
                "delivery_start": ts,
                "hour": ts.hour,
                "load_forecast": round(load, 2),
                "wind_forecast": round(wind, 2),
                "price": round(price, 2),
            }
        )
    return pl.DataFrame(rows)
