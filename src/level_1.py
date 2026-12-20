def total_vehicles(values: list[int]) -> int:
    """Computes the total traffic value among different observations

    Args:
        values: List of non-negative integers

    Returns:
        The sum of all elements of the array (integer)
    """

    total = 0

    for value in values:
        total += value

    return total


def maximum_traffic(values: list[int]) -> int:
    """Computes the maximum traffic value among different observations

    Args:
        values: List of non-negative integers

    Returns:
        The maximum element of the list (integer)

    Raises:
        ValueError if the list is empty
    """

    if len(values) == 0:
        raise ValueError("Cannot compute the maximum of an empty list")

    maximum_value = values[0]

    for value in values:
        if value > maximum_value:
            maximum_value = value

    return maximum_value


def minimum_traffic(values: list[int]) -> int:
    """Computes the maximum traffic value among different observations

    Args:
        values: List of non-negative integers

    Returns:
        The minimum element of the list (integer)

    Raises:
        ValueError if the list is empty
    """

    if len(values) == 0:
        raise ValueError("Cannot compute the minimum of an empty list")

    minimum_value = values[0]

    for value in values:
        if value < minimum_value:
            minimum_value = value

    return minimum_value


def average_traffic(values: list[int]) -> float:
    """Computes the average traffic among different observations

    Args:
        values: List of non-negative integers

    Returns:
        The average of the values (float)

    Raises:
        ValueError if the list is empty
    """

    if len(values) == 0:
        raise ValueError("Cannot compute the minimum of an empty list")

    average = total_vehicles(values) / len(values)

    return average


def count_high_traffic(values: list[int], threshold: int) -> int:
    """Computes the number of traffic values exceeding a given threshold

    Args:
        values: List of non-negative integers
        threshold: The high traffic threshold (integer)

    Returns:
        The count of traffic values exceeding the threshold
    """

    values_above_threshold = []

    for value in values:
        if value > threshold:
            values_above_threshold.append(value)

    return len(values_above_threshold)
