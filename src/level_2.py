ERRORS = {"DUPLICATE_COLUMNS": "One or more columns are duplicated in the csv file."}


# Validates a CSV file and loads it in memory
#
# Returns:
# (csv_file, error)
def load_csv(filename):
    error = {}

    header_names = []

    with open(filename, "r") as f:
        for index, row in enumerate(f.readlines()):
            cols = row.split(",")

            # First check: The header must contain each of the four required column names exactly once
            if index == 0:
                # shallow copy
                header_names = cols.copy()

                for name in header_names:
                    if header_names.count(name) > 1:
                        return ([], ERRORS["DUPLICATE_COLUMNS"])


# Reads traffic data
#
# Params:
# - filename : the csv absolute path or relative to the current working directory
def load_traffic_data(filename):
    pass


load_traffic_data("data/traffic_validation_mixed.csv")
