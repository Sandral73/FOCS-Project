from level_1 import minimum_traffic as minimum

STRATEGIES = ("fixed", "adaptive")

def simulate_intersection(arrivals_a, arrivals_b, capacity, strategy, green_duration = 2):

    if strategy not in STRATEGIES:

        raise ValueError("Invalid strategy")

    if type(capacity) is not int or not capacity > 0:

        raise ValueError("Invalid capacity")

    if type(green_duration) is not int or not green_duration > 0:

        raise ValueError("Invalid green duration")

    for value in arrivals_a + arrivals_b:

        if type(value) is not int or value < 0:

            raise ValueError("Arrivals must be nonnegative integers")

    if len(arrivals_a) != len(arrivals_b):

        raise ValueError("Arrivals list must have the same length")

    queue_a = 0
    queue_b = 0

    served_a = 0
    served_b = 0

    total_queued_vehicle_steps = 0

    queue_history_a = []
    queue_history_b = []

    turn = "A"

    for i in range(0, len(arrivals_a)):

        queue_a += arrivals_a[i]
        queue_b += arrivals_b[i]

        if strategy == "adaptive":

            turn = "A"

            if queue_b > queue_a:

                turn = "B"

        if turn == "A":

            discharge = minimum([queue_a, capacity])
            
            queue_a -= discharge
            served_a += discharge

            if (i + 1) % green_duration == 0 and strategy == "fixed":

                turn = "B"

        else:

            discharge = minimum([queue_b, capacity])

            queue_b -= discharge
            served_b += discharge

            if (i + 1) % green_duration == 0 and strategy == "fixed":
            
                turn = "A"

        queue_history_a.append(queue_a)
        queue_history_b.append(queue_b)

        total_queued_vehicle_steps += (queue_a + queue_b)

    return ({
        "served_a": served_a,
        "served_b": served_b,
        "remaining_a": queue_a,
        "remaining_b": queue_b,
        "queue_history_a": queue_history_a,
        "queue_history_b": queue_history_b,
        "total_queued_vehicle_steps": total_queued_vehicle_steps
    })

