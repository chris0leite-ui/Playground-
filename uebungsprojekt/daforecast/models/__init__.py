"""Alle Modelle an einer Stelle: `from daforecast.models import MeanModel`."""

from .base import BaseModel
from .naive import HourlyMeanModel, Lag24Model, MeanModel

__all__ = ["BaseModel", "MeanModel", "HourlyMeanModel", "Lag24Model"]
