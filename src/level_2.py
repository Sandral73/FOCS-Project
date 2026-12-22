import csv
from datetime import datetime

VALID_ROADS = {"R1", "R2", "R3"}

# High traffic thresholds obtained from Section 3.2 of the explainatory file
HT_THRESHOLDS = {"R1": 150, "R2": 300, "R3": 70}


def check_date_format(date: str) -> bool:
    """Checks if a date strictly follows the YYYY-MM-DD format.
    Thus, YYYY-M-D is not accepted.

    Args:
        values: The date in the YYYY-MM-DD format (string)

    Returns:
        True if it meets the criteria, False if it doesn't
    """

    try:
        parsed_date = datetime.strptime(date, "%Y-%m-%d")

    except ValueError:
        return False

    # * strptime also accepts "YYYY-M-D", so the date is converted back to check it is exactly YYYY-MM-DD *#

    return parsed_date.strftime("%Y-%m-%d") == date


def load_traffic_data(filename):

    records = []
    seen_keys = set()

    rejected_count = 0

    # * An OSError and its subclasses are raised by default if filename is invalid *#

    with open(filename, mode="r", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    if len(rows) == 0:
        raise ValueError("Empty file: missing header")

    fields_name = rows[0]
    rows.pop(0)
    required_columns = ("date", "hour", "road_id", "vehicles")

    for col in required_columns:
        if fields_name.count(col) != 1:
            raise ValueError(f"Invalid header: '{col}' must appear exactly once")

    date_col = fields_name.index("date")
    hour_col = fields_name.index("hour")
    road_id_col = fields_name.index("road_id")
    vehicles_col = fields_name.index("vehicles")

    for fields in rows:
        if len(fields) != 0:
            if len(fields) == len(fields_name):
                date = fields[date_col]
                hour = fields[hour_col]
                road_id = fields[road_id_col]
                vehicles = fields[vehicles_col]

                hour_valid = False
                vehicle_valid = False

                if "." not in vehicles and "." not in hour:
                    try:
                        vehicles = int(vehicles)
                        hour = int(hour)

                        if vehicles >= 0:
                            vehicle_valid = True

                        if 0 <= hour <= 23:
                            hour_valid = True
                    except ValueError:
                        hour_valid = False
                        vehicle_valid = False

                key = (date, hour, road_id)

                if (
                    road_id in VALID_ROADS
                    and hour_valid
                    and vehicle_valid
                    and check_date_format(date)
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
                else:
                    rejected_count += 1

            else:
                rejected_count += 1

    return (records, rejected_count)


def group_by_road(records):

    grouped_records = {}

    for road in VALID_ROADS:
        grouped_records[road] = []

    for record in records:
        grouped_records[record["road_id"]].append(record)

    return grouped_records


def analyze_road(records, road_id):

    grouped_records = group_by_road(records)
    selected_records = []

    if road_id in grouped_records.keys():
        selected_records = grouped_records[road_id]
        values = []

        for road in selected_records:
            values.append(road["vehicles"])

        if len(selected_records) != 0:
            return {
                "observation_count": len(values),
                "total": lv1.total_vehicles(values),
                "maximum": lv1.maximum_traffic(values),
                "minimum": lv1.minimum_traffic(values),
                "average": lv1.average_traffic(values),
            }

    return {
        "observation_count": 0,
        "total": 0,
        "maximum": None,
        "minimum": None,
        "average": None,
    }


def format_value(value, decimals=0):

    if value is None:
        return "unavailable"

    return f"{value:.{decimals}f}"


def print_summary_table(records):

    print(
        f"{'Road':<6}{'Observations':>14}{'Total':>8}{'Average':>13}{'Minimum':>13}{'Maximum':>13}"
    )

    for road in VALID_ROADS:
        stats = analyze_road(records, road)

        print(
            f"{road:<6}"
            f"{stats['observation_count']:>14}"
            f"{stats['total']:>8}"
            f"{format_value(stats['average'], 2):>13}"
            f"{format_value(stats['minimum']):>13}"
            f"{format_value(stats['maximum']):>13}"
        )


if __name__ == "__main__":
    load_traffic_data("../data/traffic_validation_mixed.csv")
