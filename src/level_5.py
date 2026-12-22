import csv
import datetime as dt
import json
import os
import random as rd

from level_2 import (
    HT_THRESHOLDS,
    VALID_ROADS,
    analyze_road,
    check_date_format,
    load_traffic_data,
    print_summary_table,
)
from level_3 import detect_high_traffic, get_peak_hours
from level_4 import plot_daily_traffic, plot_road_comparison, plot_traffic_distribution

os.makedirs("data", exist_ok=True)

HOUR_MULTIPLIERS = [0.25, 1, 1.75]
ROAD_MULTIPLIERS = {
    "R1": 1,
    "R2": 2,
    "R3": 0.5,
}

PREDEFINED_REPORT_PATH = "./report.json"
PREDEFINED_GENERATED_DATA_PATH = "./data/generated_data.csv"


def generate_traffic(road_id, start_date, days, seed):

    rng = rd.Random(seed)
    records = []

    date = dt.date.fromisoformat(start_date)

    for day in range(0, days):
        for hour in range(0, 24):
            if hour <= 5 or 20 <= hour:
                hour_multiplier = HOUR_MULTIPLIERS[0]

            elif 10 <= hour <= 15:
                hour_multiplier = HOUR_MULTIPLIERS[1]

            else:
                hour_multiplier = HOUR_MULTIPLIERS[2]

            vehicles_count = (
                rng.randint(75, 125) * ROAD_MULTIPLIERS[road_id] * hour_multiplier
            )
            vehicles_count = round(vehicles_count)

            records.append(
                {
                    "date": date.isoformat(),
                    "hour": hour,
                    "road_id": road_id,
                    "vehicles": vehicles_count,
                }
            )

        date = date + dt.timedelta(days=1)

    return records


def write_to_csv_file(records, filename=PREDEFINED_GENERATED_DATA_PATH):

    try:
        with open(filename, mode="w", newline="") as f:
            writer = csv.DictWriter(
                f, fieldnames=["date", "hour", "road_id", "vehicles"]
            )
            writer.writeheader()
            writer.writerows(records)

    except OSError:
        print(f"Error: could not write the data onto '{filename}'.")

        return False

    return True


def export_report(results, filename=PREDEFINED_REPORT_PATH):

    try:
        with open(filename, mode="w") as f:
            json.dump(results, f, indent=4)

    except OSError:
        print(f"Error: could not write the report onto '{filename}'.")

        return False

    return True


def print_menu():

    print()
    print("===== Traffic Flow Analyzer =====")
    print("1. Load data")
    print("2. Display statistics")
    print("3. Analyze high traffic")
    print("4. Generate plots")
    print("5. Generate synthetic data")
    print("6. Export report")
    print("7. Exit")


def main():

    records = None
    selection = ""

    while selection != "7":
        print_menu()

        selection = input("Make your selection: ").strip()

        if selection == "1":
            filename = input("CSV file path: ").strip()

            try:
                records, rejected_count = load_traffic_data(filename)
                print(f"Loaded {len(records)} records, {rejected_count} rows rejected.")

            except OSError:
                print(f"Error: the file '{filename}' could not be opened.")
            except ValueError as error:
                print(f"Error: invalid file ({error}).")

        elif selection == "5":
            road_id = input("Road (R1, R2, R3): ").strip()
            start_date = input("Start date (YYYY-MM-DD): ").strip()
            days = input("Number of days: ").strip()
            seed = input("Seed (integer): ").strip()
            filename = input("CSV file path to save the synthetic data onto: ").strip()

            if road_id not in VALID_ROADS:
                print("Invalid road ID.")

            elif not check_date_format(start_date):
                print("Invalid date, use YYYY-MM-DD.")

            elif not days.isdigit() or int(days) == 0:
                print("The number of days must be a positive integer.")

            elif not (seed.isdigit() or (seed.startswith("-") and seed[1:].isdigit())):
                print("The seed must be an integer.")

            else:
                synthetic_data = generate_traffic(
                    road_id, start_date, int(days), int(seed)
                )

                if not filename.endswith(".csv"):
                    filename = PREDEFINED_GENERATED_DATA_PATH

                if write_to_csv_file(synthetic_data, filename):
                    print(f"Generated {len(synthetic_data)} records in {filename}")

        elif selection == "7":
            print("Goodbye!")

        elif selection in ("2", "3", "4", "6"):
            if records is not None:
                if selection == "2":
                    print_summary_table(records)

                elif selection == "3":
                    results = detect_high_traffic(records, HT_THRESHOLDS)

                    print(
                        f"{'Road':<6}{'High hours':>12}{'Percentage':>13}{'Max at':>18}"
                    )

                    for road in VALID_ROADS:
                        entry = results[road]

                        if entry["high_traffic_percentage"] is None:
                            percentage = "unavailable"
                            max_at = "unavailable"

                        else:
                            percentage = f"{entry['high_traffic_percentage']:.2f}%"
                            max_at = f"{entry['max_date']} {entry['max_hour']:02d}:00"

                        print(
                            f"{road:<6}{entry['high_traffic_count']:>12}{percentage:>13}{max_at:>18}"
                        )

                elif selection == "4":
                    road_id = input("Road (R1, R2, R3): ").strip()
                    date = input("Date for the daily plot (YYYY-MM-DD): ").strip()

                    if road_id not in VALID_ROADS:
                        print("Invalid road ID.")

                    elif not check_date_format(date):
                        print("Invalid date, use YYYY-MM-DD.")

                    else:
                        distribution_filename = plot_traffic_distribution(
                            records, road_id
                        )
                        comparison_filename = plot_road_comparison(records)
                        traffic_filename = plot_daily_traffic(records, road_id, date)

                        for label, saved in (
                            ("Daily traffic", traffic_filename),
                            ("Road comparison", comparison_filename),
                            ("Traffic distribution", distribution_filename),
                        ):
                            if saved:
                                print(f"{label} saved on: {saved}")

                else:
                    filename = input("JSON file path to save the report onto: ").strip()

                    if not filename.endswith(".json"):
                        filename = PREDEFINED_REPORT_PATH

                    high_traffic_detection = detect_high_traffic(records, HT_THRESHOLDS)
                    peak_hours = get_peak_hours(records)
                    results = {}

                    for road in VALID_ROADS:
                        results[road] = {
                            "high_traffic_count": high_traffic_detection[road][
                                "high_traffic_count"
                            ],
                            "high_traffic_percentage": high_traffic_detection[road][
                                "high_traffic_percentage"
                            ],
                            "peak_hour": peak_hours[road]["peak_hour"],
                        }

                        road_analysis = analyze_road(records, road)

                        for statistic, value in road_analysis.items():
                            results[road][statistic] = value

                    if export_report(results, filename):
                        print(f"Report saved to {filename}")

            else:
                print(
                    "No records have been loaded! Load some records before calling this action."
                )

        else:
            print("Invalid selection!")


if __name__ == "__main__":
    main()
