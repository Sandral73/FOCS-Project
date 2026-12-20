import random as rd
import datetime as dt
import csv
import json
from level_2 import load_traffic_data, check_date_format, VALID_ROADS, print_summary_table
from level_4 import plot_daily_traffic, plot_road_comparison, plot_traffic_distribution

HOUR_MULTIPLIERS = [.25, 1, 1.75]
ROAD_MULTIPLIERS = {
    "R1": 1,
    "R2": 2,
    "R3": .5,
}

PREDEFINED_REPORT_PATH = "./report.json"

def generate_traffic(road_id, start_date, days, seed):

    rng = rd.Random(seed)
    records = []

    date = dt.date.fromisoformat()

    for day in range(0, days):

        for hour in range(0, 24):

            if hour <= 5 or 20 <= hour:

                hour_multiplier = HOUR_MULTIPLIERS[0]

            elif 10 <= hour <= 15:

                hour_multiplier = HOUR_MULTIPLIERS[1]

            else:

                hour_multiplier = HOUR_MULTIPLIERS[2]

            vehicles_count = rng.randint(75, 125) * ROAD_MULTIPLIERS[road_id] * hour_multiplier
            vehicles_count = round(vehicles_count)

            records.append({
                "date": date.isoformat(),
                "hour": hour, 
                "road_id": road_id, 
                "vehicles": vehicles_count
            })

        date = start_date + dt.timedelta(days=day + 1)

    return records

def write_to_csv_file(records, filename="./data/generated_data.csv"):

    with open(filename, mode="w", newline="") as f:

        writer = csv.DictWriter(f, fieldnames=["date", "hour", "road_id", "vehicles"])
        writer.writeheader()
        writer.writerows(records)

def export_report(results, filename=PREDEFINED_REPORT_PATH):

    with open(filename, mode = "w") as f:

        json.dump(results, f, indent=4)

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
            records, rejected_count = load_traffic_data(filename)

            print(f"File loaded, with {rejected_count} rejected rows")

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

                synthetic_data = generate_traffic(road_id, start_date, days, seed)

                if filename.endswith(".csv"):

                    write_to_csv_file(synthetic_data, filename)

                else:

                    write_to_csv_file(synthetic_data)

        elif selection == "7":

            print("Goodbye!")

        elif records is not None:

            if selection == "2":

                print_summary_table(records)

            elif selection == "3":

                pass

            elif selection == "4":

                road_id = input("Road (R1, R2, R3): ").strip()
                date = input("Date for the daily plot (YYYY-MM-DD): ").strip()

                if road_id not in VALID_ROADS:

                    print("Invalid road ID.")

                elif not check_date_format(date):

                    print("Invalid date, use YYYY-MM-DD.")

                else:

                    print(f"Traffic distribution saved on: {plot_traffic_distribution(records, road_id)}\nRoad comparison saved on: {plot_road_comparison(records)}\nDaily traffic saved on: {plot_daily_traffic(records, road_id)}")

            elif selection == "6":

                filename = input("JSON file path to save the report onto: ").strip()

                if not filename.endswith(".json"):

                    filename=PREDEFINED_REPORT_PATH

                export_report(records, filename)

                print(f"Report saved to {filename}")

if __name__ == "__main__":

    main()