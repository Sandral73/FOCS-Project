import datetime as dt

from level_1 import maximum_traffic as maximum
from level_2 import group_by_road


def are_consecutive(date_hour_1: tuple[str, int], date_hour_2: tuple[str, int]) -> bool:

    date_1, hour_1 = date_hour_1
    date_2, hour_2 = date_hour_2

    date_1 = dt.date.fromisoformat(date_1)
    date_2 = dt.date.fromisoformat(date_2)

    if (
        (
            date_1 == date_2 and abs(hour_1 - hour_2) == 1
        )  # Check if the dates are the same and the observations are one hour apart
        or (
            ((date_1 + dt.timedelta(days=1)) == date_2 and hour_1 - hour_2 == 23)
            or ((date_1 - dt.timedelta(days=1)) == date_2 and hour_2 - hour_1 == 23)
        )  # Check if the dates are consecutive and one observation happens at 23:00 and the following at 00:00
    ):
        return True

    return False


def format_timestamp(date: str, hour: int) -> str:

    return f"{date} {hour:02d}:00:00"


def append_output(
    output: list[dict],
    road_id: str,
    start: str,
    end: str,
    duration_hours: int,
    max_vehicles: int,
):

    # * No need to return output thanks to lists' mutability *#

    output.append(
        {
            "road_id": road_id,
            "start": start,
            "end": end,
            "duration_hours": duration_hours,
            "max_vehicles": max_vehicles,
        }
    )


def detect_high_traffic_periods(records: list[dict], thresholds: dict) -> list[dict]:

    grouped_records = group_by_road(records)
    output = []

    for road_id, road_records in grouped_records.items():
        sorted_records = sorted(road_records, key=lambda x: (x["date"], x["hour"]))
        threshold = thresholds[road_id]

        duration_hours = 0
        previous_date = tuple()
        start = ""
        vehicles_list = []

        for record in sorted_records:
            current_date = (record["date"], record["hour"])
            vehicles = record["vehicles"]

            if vehicles > threshold:
                if duration_hours != 0 and not are_consecutive(
                    previous_date, current_date
                ):
                    append_output(
                        output,
                        road_id,
                        start,
                        format_timestamp(previous_date[0], previous_date[1]),
                        duration_hours,
                        maximum(vehicles_list),
                    )

                    duration_hours = 0
                    vehicles_list = []

                if duration_hours == 0:
                    start = format_timestamp(record["date"], record["hour"])

                duration_hours += 1
                previous_date = current_date
                vehicles_list.append(vehicles)

        if duration_hours != 0:
            append_output(
                output,
                road_id,
                start,
                format_timestamp(previous_date[0], previous_date[1]),
                duration_hours,
                maximum(vehicles_list),
            )

    sorted_output = sorted(output, key=lambda x: (x["road_id"], x["start"]))

    return sorted_output
