from level_1 import *
from level_2 import check_date_format, VALID_ROADS
import datetime as dt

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
    obervation_records_vehicles = []

    for i in range(0, lookback_days):

        date = date - dt.timedelta(days=i + 1)

        for record in records:

            if record["road_id"] == road_id and record["hour"] == hour and record["date"] == date.isoformat():

                obervation_records_vehicles.append(record["vehicles"])

    if len(obervation_records_vehicles) == 0:

        return None

    return total_vehicles(obervation_records_vehicles) / len(obervation_records_vehicles)


