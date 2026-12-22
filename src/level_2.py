import csv
from datetime import datetime

from src.level_1 import (
    average_traffic,
    maximum_traffic,
    minimum_traffic,
    total_vehicles,
)

# The set of all the valid roads obtained from Section 3.0 of the explainatory file
ROADS = ("R1", "R2", "R3")

# High traffic thresholds obtained from Section 3.2 of the explainatory file
HT_THRESHOLDS = {"R1": 150, "R2": 300, "R3": 70}


def check_valid_date(date: str) -> bool:
    """Checks if a date strictly follows the YYYY-MM-DD format.
    Thus, YYYY-M-D is not accepted.

    Args:
        date: The date in the YYYY-MM-DD format (string)

    Returns:
        True if it meets the criteria, False if it doesn't
    """

    try:
        parsed_date = datetime.strptime(date, "%Y-%m-%d")
        # strptime also accepts "YYYY-M-D", so the date is converted back to check
        # it is exactly YYYY-MM-DD

        valid = parsed_date.strftime("%Y-%m-%d") == date

        return valid
    except ValueError:
        return False


def check_valid_vehicles(value: str) -> bool:
    """Checks if the given vehicle value is valid

    Args:
        value: The non-negative vehicle value (string)

    Returns:
        True if it meets the criteria, False if it doesn't
    """

    vehicle_valid = True
    try:
        vehicles = int(value)

        if not vehicles >= 0:
            vehicle_valid = False
    except ValueError:
        vehicle_valid = False

    return vehicle_valid


def check_valid_hour(value: str) -> bool:
    """Checks if a the given hour value is valid

    Args:
        value: The hour, which has to be comprised between 0 and 23 (string)

    Returns:
        True if it meets the criteria, False if it doesn't
    """

    hour_valid = True
    try:
        hour = int(value)

        if not 0 <= hour <= 23:
            hour_valid = False
    except ValueError:
        hour_valid = False

    return hour_valid


# TODO: proof-check if empty rows are counted as rejected
def load_traffic_data(filename: str) -> tuple[list[dict], int]:
    """Loads a csv file containing the traffic data into memory
    The file is required to have:
        1. Each header exactly once
        2. date, hour, road_id and vehicles headers

    Some rows may be rejected according to the criteria shown in the
    section 5 of the explanatory file

    Args:
        filename: The absolute or relative path to the CSV file

    Returns:
        A tuple (records, rejected_count) containing a list of parsed records to
        python dicts and the number of rejected rows

    Raises:
        ValueError if headers are invalid
        OSError (or its subclasses) is propagated if it fails to open the file
    """

    # An OSError and its subclasses are raised by default if the file cannot be opened
    with open(filename, mode="r", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    if len(rows) == 0:
        raise ValueError("Missing headers, the file is empty")

    headers_row = rows.pop(0)
    required_headers = ("date", "hour", "road_id", "vehicles")

    for required_header in required_headers:
        if headers_row.count(required_header) != 1:
            raise ValueError(
                f"Invalid header: '{required_header}' must appear exactly once"
            )

    date_col = headers_row.index("date")
    hour_col = headers_row.index("hour")
    road_id_col = headers_row.index("road_id")
    vehicles_col = headers_row.index("vehicles")

    records = []
    seen_keys = set()
    rejected_count = 0

    for row_fields in rows:
        if len(row_fields) == 0:
            pass  # skip empty rows
        elif len(row_fields) != len(headers_row):
            rejected_count += 1
        else:
            date = row_fields[date_col]
            hour = row_fields[hour_col]
            road_id = row_fields[road_id_col]
            vehicles = row_fields[vehicles_col]

            key = (date, hour, road_id)

            if (
                road_id in ROADS
                and check_valid_hour(hour)
                and check_valid_vehicles(vehicles)
                and check_valid_date(date)
                and key not in seen_keys
            ):
                records.append(
                    {
                        "date": date,
                        "hour": hour,
                        "road_id": road_id,
                        "vehicles": vehicles,
                    }
                )

                seen_keys.add(key)

    return (records, rejected_count)


def group_by_road(records: list[dict]) -> dict:
    """Groups records by their road_id. Order is preserved

    Args:
        records: The records obtained from load_traffic_data(...)[0]

    Returns:
        A dict containing for each road_id a list of records
    """

    grouped_records = {}

    # initialize gropued_records keys
    for road in ROADS:
        grouped_records[road] = []

    for record in records:
        grouped_records[record["road_id"]].append(record)

    return grouped_records


def analyze_road(records: list[dict], road_id: str) -> dict:
    """Return a dictionary with keys observation_count, total, average, minimum,
    and maximum relative to the selected road_id, based on the provided records.

    Args:
        records: The records obtained from load_traffic_data(...)[0]

    Returns:
        A with keys observation_count, total, average, minimum,
        and maximum based on the provided records.
    """

    grouped_records = group_by_road(records)

    if road_id in grouped_records.keys():
        selected_records = grouped_records[road_id]
        values = []

        for road in selected_records:
            values.append(road["vehicles"])

        if len(values) != 0:
            return {
                "observation_count": len(values),
                "total": total_vehicles(values),
                "maximum": maximum_traffic(values),
                "minimum": minimum_traffic(values),
                "average": average_traffic(values),
            }

    return {
        "observation_count": 0,
        "total": 0,
        "maximum": None,
        "minimum": None,
        "average": None,
    }


def format_value(value: str | int | float, decimals=0) -> str:
    """Formats a value and returns unavailable if value = None

    Args:
        value (int, float, str)
        decimals (optional)

    Returns:
        The string containing the formatted value
    """

    if value is None:
        return "unavailable"

    return f"{value:.{decimals}f}"


def print_summary_table(records: list[dict]):
    """Prints a summary table for the given records

    Args:
        records: The records obtained from load_traffic_data(...)[0]
    """

    print(
        f"{'Road':<6}{'Observations':>14}{'Total':>8}{'Average':>13}{'Minimum':>13}{'Maximum':>13}"
    )

    for road in ROADS:
        stats = analyze_road(records, road)

        print(
            f"{road:<6}"
            f"{stats['observation_count']:>14}"
            f"{stats['total']:>8}"
            f"{format_value(stats['average'], 2):>13}"
            f"{format_value(stats['minimum']):>13}"
            f"{format_value(stats['maximum']):>13}"
        )
