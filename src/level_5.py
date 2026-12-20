import random as rd
from level_2 import is_a_leap_year

hour_multipliers = [.25, 1, 1.75]
road_multipliers = {
    "R1": 1,
    "R2": 2,
    "R3": .5,
}

month_days = {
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

def get_following_date(date):

    date = date.split("-")

    year = int(date[0])
    month = int(date[1])
    day = int(date[2])

    if month == 2:

        days_in_the_month = month_days[is_a_leap_year(year)]

    else:

        days_in_the_month = month_days[month]

    if day == days_in_the_month:

        if month != 12:

            pass

def generate_traffic(road_id, days, seed, start_date):

    rng = rd.Random(seed)
    records = []

    for day in range(0, days):

        for hour in range(0, 24):

            if hour <= 5 or 20 <= hour:

                hour_multiplier = hour_multipliers[0]

            elif 10 <= hour <= 15:

                hour_multiplier = hour_multipliers[1]

            else:

                hour_multiplier = hour_multipliers[2]

            vehicles_count = rng.randint(75, 125) * road_multipliers[road_id] * hour_multiplier

            records.append({
                "date": date,
                "hour": hour, 
                "road_id": road_id, 
                "vehicles": vehicles_count
            })