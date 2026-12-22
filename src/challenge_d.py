import datetime as dt

from level_1 import average_traffic as average
from level_2 import VALID_ROADS, check_date_format


def evaluate_forecasts(records, lookback_days):

    dates = sorted(set(r["date"] for r in records))
    history_len = len(dates) * 4 // 5

    test = []

    for i in range(history_len, len(dates)):
        test.append(dates[i])

    actual = []
    predicted = []

    for record in records:
        if record["date"] in test:
            p = forecast_traffic(
                records,
                record["road_id"],
                record["date"],
                record["hour"],
                lookback_days,
            )

            if p is not None:
                actual.append(record["vehicles"])
                predicted.append(p)

    if len(actual) == 0:
        return (0, None)

    else:
        return (len(actual), mean_absolute_error(actual, predicted))


def forecast_traffic(records, road_id, target_date, hour, lookback_days):

    if type(hour) is not int or not 0 <= hour <= 23:
        raise ValueError("Invalid hour")

    if not check_date_format(target_date):
        raise ValueError("Invalid date format")

    if type(lookback_days) is not int or not lookback_days > 0:
        raise ValueError("Invalid loockback days value")

    if road_id not in VALID_ROADS:
        raise ValueError("Invalid road ID")

    date = dt.date.fromisoformat(target_date)
    observation_records_vehicles = []

    for i in range(0, lookback_days):
        date = date - dt.timedelta(days=1)

        for record in records:
            if (
                record["road_id"] == road_id
                and record["hour"] == hour
                and record["date"] == date.isoformat()
            ):
                observation_records_vehicles.append(record["vehicles"])

    if len(observation_records_vehicles) == 0:
        return None

    return average(observation_records_vehicles)


def mean_absolute_error(actual, predicted):

    if len(actual) != len(predicted) or len(actual) == 0:
        raise ValueError("The lists must have the same size and be nonempty")

    differences = []

    for i in range(0, len(actual)):
        differences.append(abs(actual[i] - predicted[i]))

    return average(differences)
