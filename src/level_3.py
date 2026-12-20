from datetime import datetime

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
    pass
