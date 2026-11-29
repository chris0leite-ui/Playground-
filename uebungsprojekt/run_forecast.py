"""Einstiegspunkt: `python run_forecast.py` vergleicht die Modelle."""

from daforecast import config
from daforecast.data import make_prices
from daforecast.evaluate import train_test_split
from daforecast.features import add_features
from daforecast.models import HourlyMeanModel, Lag24Model, MeanModel

MODELS = [MeanModel(), HourlyMeanModel(), Lag24Model()]


def main() -> None:
    df = add_features(make_prices())
    train, test = train_test_split(df)
    print(f"{config.AREA}: {train.height} Stunden Training, {test.height} Stunden Test")
    for model in MODELS:
        model.fit(train)
        print(f"{model.name:<16} MAE = {model.score(test):6.2f} EUR/MWh")


if __name__ == "__main__":
    main()
