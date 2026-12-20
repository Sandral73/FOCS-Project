import matplotlib.pyplot as plt
from level_1 import maximum_traffic as maximum
from level_2 import analyze_road

VALID_ROADS = ("R1", "R2", "R3")

thresholds = {
    "R1": 150,
    "R2": 300,
    "R3": 70
}

#* Thresholds obtained from Section 3.2 of the explainatory file

def plot_daily_traffic(records, road_id, date, filename="./daily_traffic.png"):

    xy = {}
    f = False

    for hour in range(0, 24):

        xy[hour] = float("nan")

    for record in records:

        if record["date"] == date and record["road_id"] == road_id:

            xy[record["hour"]] = record["vehicles"]
            f = True

    if not f:

        print("The selection contains no record.")

        return False

    plt.figure()

    top = maximum([maximum(xy.values()), thresholds[road_id]])

    plt.ylim(0, top * 1.1)
    plt.xlim(-1, 24)

    plt.xlabel("Hour of day")
    plt.ylabel("Vehicles per hour")

    plt.title(f"Hourly traffic on {road_id}, {date}")

    plt.plot(list(xy.keys()), list(xy.values()), marker="o", lw=3, ms=7.5, label=f"Vehicles per hour")
    plt.axhline(thresholds[road_id], color="grey", linestyle="--", label=f"{road_id} threshold")

    plt.legend()

    plt.savefig(filename)

    plt.close()

    return filename

def plot_road_comparison(records, filename="./road_comparison.png"):

    xy = {}

    for road in VALID_ROADS:

        average = analyze_road(records, road)["average"]

        if average is not None:

            xy[road] = average

    if len(xy) == 0:
    
        print("The selection contains no record.")

        return False

    plt.figure()

    plt.bar(list(xy.keys()), list(xy.values()))

    plt.title("Average hourly traffic by road")

    plt.xlabel("Road")
    plt.ylabel("Average vehicles per hour")

    plt.savefig(filename)

    plt.close()

    return filename

def plot_traffic_distribution(records, road_id, filename="./traffic_distribution.png"):

    vehicles = []

    for record in records:

        if record["road_id"] == road_id:

            vehicles.append(record["vehicles"])

    if len(vehicles) == 0:
    
        print("The selection contains no record.")

        return False

    bins = maximum([1, round(len(vehicles) ** 0.5)])

    plt.figure()
    
    plt.hist(vehicles, bins=bins, edgecolor="black", label=f"{road_id} hourly counts")
    
    plt.xlabel("Vehicles per hour")
    plt.ylabel("Number of hours")
    plt.legend()

    plt.title(f"Distribution of hourly traffic counts, {road_id}")

    plt.savefig(filename)

    plt.close()

    return filename