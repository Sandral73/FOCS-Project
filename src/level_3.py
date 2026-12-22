from datetime import datetime, timedelta

import level_2 as lv2


def detect_high_traffic(records, thresholds):

    # Observations above threshold

    # TODO: check if this literal is approved for the exam
    oat = {
        road_id: {
            "high_traffic_count": 0,
            "high_traffic_percentage": None,
            "max_date": None,
            "max_hour": None,
        }
        for road_id in lv2.VALID_ROADS
    }

    # TODO: check if this literal is approved for the exam
    analysis_output = {
        road_id: lv2.analyze_road(records, road_id) for road_id in lv2.VALID_ROADS
    }

    for record in records:
        road_id = record["road_id"]

        if record["vehicles"] > thresholds[road_id]:
            oat[road_id]["high_traffic_count"] += 1

        if record["vehicles"] == analysis_output[road_id]["maximum"]:
            old_date = oat[road_id]["max_date"]
            old_hour = oat[road_id]["max_hour"]

            if old_date is None or (record["date"], record["hour"]) < (
                old_date,
                old_hour,
            ):
                oat[road_id]["max_date"] = record["date"]
                oat[road_id]["max_hour"] = record["hour"]

    for road_id in lv2.VALID_ROADS:
        observation_count = analysis_output[road_id]["observation_count"]

        if observation_count > 0:  # Prevents division by 0
            oat[road_id]["high_traffic_percentage"] = (
                oat[road_id]["high_traffic_count"] / observation_count * 100
            )

    return oat


def moving_average(values, window_size):

    k = window_size
    if values == []:
        raise ValueError("The values list must not be empty")

    if type(k) is not int or k > len(values) or k <= 0:
        raise ValueError(
            f"Window size should be a positive integer at most equal to the number of values ({len(values)}), got: {k}"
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

    # TODO: remove this raise, no mention in Trovo's file

    # if len(records) < window:
    #    raise ValueError(
    #        f"The number of records ({len(records)}) must be higher than {window}"
    #    )

    output = {}

    for road_id, records_of_road in lv2.group_by_road(records).items():
        output[road_id] = []

        sorted_records = sorted(records_of_road, key=lambda x: (x["date"], x["hour"]))

        for i in range(len(sorted_records) - window + 1):
            valid = True
            ma = 0

            for j in range(window):
                if j != k:
                    t0 = datetime.strptime(
                        sorted_records[i + j]["date"],
                        "%Y-%m-%d",
                    )
                    t0 = t0.replace(hour=sorted_records[i + j]["hour"])

                    t1 = datetime.strptime(
                        sorted_records[i + j + 1]["date"],
                        "%Y-%m-%d",
                    )
                    t1 = t1.replace(hour=sorted_records[i + j + 1]["hour"])

                    if t1 - t0 != timedelta(hours=1):
                        valid = False
                        # print(t1 - t0, t1, t0)

                if valid:
                    ma += sorted_records[i + j]["vehicles"] / window

            if valid:
                output[road_id].append(
                    {
                        "date": sorted_records[i + k]["date"],
                        "hour": sorted_records[i + k]["hour"],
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

    return output  # TODO: Add none


def get_peak_hours(records):

    output = {}

    for road_id, road_stats in traffic_hours_by_road(records).items():
        max_average = 0
        max_hour = None

        for hour, stats in road_stats.items():
            if (
                max_hour is None
                or stats["average"] > max_average
                or (stats["average"] == max_average and hour < max_hour)
            ):
                max_average = stats["average"]
                max_hour = hour

        if max_hour is None:
            max_average = None

        output[road_id] = {"peak_hour": max_hour, "average_traffic": max_average}

    return output


if __name__ == "__main__":
    print(
        get_peak_hours(lv2.load_traffic_data("../data/traffic_reference_7days.csv")[0])
    )
