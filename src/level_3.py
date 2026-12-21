from datetime import datetime, timedelta
from multiprocessing import Value

import level_2 as lv2


def detect_high_traffic(records, thresholds):

    # Observations above threshold
    oat = {
        lv2.VALID_ROADS[0]: {},
        lv2.VALID_ROADS[1]: {},
        lv2.VALID_ROADS[2]: {},
    }

    # TODO: check if this literal is approved for the exam
    analysis_output = {
        road_id: lv2.analyze_road(records, road_id) for road_id in lv2.VALID_ROADS
    }

    for record in records:
        road_id = record["road_id"]

        if record["vehicles"] > thresholds[road_id]:
            oat[road_id]["high_traffic_count"] = (
                oat[road_id].get("high_traffic_count", 0) + 1
            )

        if record["vehicles"] == analysis_output[road_id]["maximum"]:
            if not "max_date" in oat[road_id].keys():
                oat[road_id]["max_date"] = record["date"]
                oat[road_id]["max_hour"] = record["hour"]
            else:
                new_dt = datetime.strftime(record["date"], "%Y-%m-%d")
                old_dt = datetime.strftime(oat[road_id]["max_date"], "%Y-%m-%d")

                if new_dt < old_dt or (
                    new_dt == old_dt and record["hour"] < oat[road_id]["max_hour"]
                ):
                    oat[road_id]["max_date"] = record["date"]
                    oat[road_id]["max_hour"] = record["hour"]

    for road_id in lv2.VALID_ROADS:
        oat[road_id]["high_traffic_percentage"] = (
            oat[road_id]["high_traffic_count"]
            / analysis_output[road_id]["observation_count"]
        )

    return oat


def moving_average(values, window_size):

    k = window_size
    if values == []:
        raise ValueError("The values list must not be empty")

    if k > len(values):
        raise ValueError(
            f"Window size should be smaller than the number of values ({len(values)}), got: {k}"
        )

    mas = []

    for i in range(k - 1, len(values)):
        _sum = 0
        for j in range(i - k + 1, i + 1):
            _sum += values[j]

        mas.append(_sum / k)

    return mas


def moving_averages_by_road(records):

    window = 3
    k = window - 1  # 0 based window

    if len(records) < window:
        raise ValueError(
            f"The number of records ({len(records)}) must be higher than {window}"
        )

    output = {}

    for road_id, records_of_road in lv2.group_by_road(records).items():
        output[road_id] = []

        records = sorted(records_of_road, key=lambda x: (x["date"], x["hour"]))

        for i in range(len(records) - window):
            valid = True
            ma = 0

            for j in range(window):
                if j != k:
                    t0 = datetime.strptime(
                        records[i + j]["date"],
                        "%Y-%m-%d",
                    )
                    t0 = t0.replace(hour=records[i + j]["hour"])

                    t1 = datetime.strptime(
                        records[i + j + 1]["date"],
                        "%Y-%m-%d",
                    )
                    t1 = t1.replace(hour=records[i + j + 1]["hour"])

                    if t1 - t0 != timedelta(hours=1):
                        valid = False
                        print(t1 - t0, t1, t0)

                if valid:
                    ma += records[i + j]["vehicles"] / window

            if valid:
                output[road_id].append(
                    {
                        "date": records[i + k]["date"],
                        "hour": records[i + k]["hour"],
                        "moving_average": ma,
                    }
                )

    return output  # TODO: add NONE


def traffic_hours_by_road(records):
    output = {}

    for road_id, records_of_road in lv2.group_by_road(records).items():
        output[road_id] = {}

        for record in records_of_road:
            if not record["hour"] in output[road_id].keys():
                output[road_id][record["hour"]] = {
                    "total_traffic": 0,
                    "total_records": 0,
                    "average": 0,
                }

            output[road_id][record["hour"]]["total_traffic"] += record["vehicles"]
            output[road_id][record["hour"]]["total_records"] += 1

    for road_stats in output.values():
        for stats in road_stats.values():
            stats["average"] = stats["total_traffic"] / stats["total_records"]

    return output  # TODO: add NONE


def get_peak_hours(records):

    output = {}

    for road_id, road_stats in traffic_hours_by_road(records).items():
        max_average = 0
        max_hour = 0

        for hour, stats in road_stats.items():
            if (
                stats["average"] > max_average
                or stats["average"] == max_average
                and hour < max_hour
            ):
                max_average = stats["average"]
                max_hour = hour

        output[road_id] = {"peak_hour": max_hour, "average_traffic": max_average}

    return output


print(get_peak_hours(lv2.load_traffic_data("../data/traffic_reference_7days.csv")[0]))
