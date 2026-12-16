def maximum_traffic(values):

    #* All integers are positive so it is a placeholder

    if len(values) == 0:

        return 

    maximum_value = -1

    for value in values:

        if value  > maximum_value:

            maximum_value = value

    return maximum_value

def minimum_traffic(values):

    minimum_value = values[0]

    for value in values:

        if value < minimum_value:

            minimum_value = value

    return minimum_value

def total_vehicles(values):

    total = 0

    for value in values:

        total += value

    return total

def average_traffic(values):

    total = total_vehicles(values)

    return total / len(values)

def count_high_traffic(values, threshold):

    values_above_threshold = []

    for value in values:

        if value > threshold:

            values_above_threshold.append(value)

    return (maximum_traffic(values_above_threshold), minimum_traffic(values_above_threshold), average_traffic(values_above_threshold), average_traffic(values_above_threshold))