import level_1 as lv1

VALID_ROADS = ("R1", "R2", "R3")

HIGH_TRAFFIC_THRESHOLDS = {"R1": 150, "R2": 300, "R3": 70}

DAYS_IN_MONTH = {
    1: 31,
    2: [28, 29],
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31,
}


def is_a_leap_year(year):

    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def check_date_format(date):

    date = date.split("-")

    if (
        len(date) == 3
        and len(date[0]) == 4
        and len(date[1]) == len(date[2])
        and len(date[1]) == 2
    ):
        try:
            year = int(date[0])
            month = int(date[1])
            day = int(date[2])

            if 1 <= month <= 12:
                if month == 2:
                    return 1 <= day <= DAYS_IN_MONTH[month][is_a_leap_year(year)]

                else:
                    return 1 <= day <= DAYS_IN_MONTH[month]

        except ValueError:
            return False

    return False


def load_traffic_data(filename):

    lines = []
    records = []
    seen_keys = set()

    rejected_count = 0

    # * An OsError and its subclasses are raised by default if filename is invalid *#

    with open(filename, mode="r") as f:
        lines = f.readlines()

    if len(lines) == 0:
        raise ValueError("Empty file: missing header")

    header = lines[0]
    header = header.rstrip("\r\n")
    fields_name = header.split(",")

    lines.pop(0)

    for col in ("date", "hour", "road_id", "vehicles"):
        if fields_name.count(col) != 1:
            raise ValueError(f"Invalid header: '{col}' must appear exactly once")

    date_col = fields_name.index("date")
    hour_col = fields_name.index("hour")
    road_id_col = fields_name.index("road_id")
    vehicles_col = fields_name.index("vehicles")

    for line in lines:
        line = line.rstrip("\r\n")

        if line.strip() != "":
            fields = line.split(",")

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


def format_value(value):

    if value is None:
        return "unavailable"

    return value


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
            f"{format_value(stats['average']):>13}"
            f"{format_value(stats['minimum']):>13}"
            f"{format_value(stats['maximum']):>13}"
        )
