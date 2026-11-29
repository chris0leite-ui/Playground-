"""Zentrale Einstellungen. Andere Module importieren von hier."""

AREA = "DE"
N_DAYS = 28
TEST_DAYS = 7
HORIZON_HOURS = 24
SEED = 42

FEATURES = ["price_lag_24", "residual_load"]
TARGET = "price"
