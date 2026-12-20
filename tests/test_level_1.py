import src.level_1 as lv1

if __name__ == "__main__":
    traffic = [85, 145, 170, 110, 95, 180]

    assert lv1.total_vehicles(traffic) == 785, "total_vehicles failed"
    assert round(lv1.average_traffic(traffic), 2) == 130.83, "average_traffic failed"
    assert lv1.maximum_traffic(traffic) == 180, "maximum_traffic failed"
    assert lv1.minimum_traffic(traffic) == 85, "minimum_traffic failed"
    assert lv1.count_high_traffic(traffic, 150) == 2, "count_high_traffic failed"

    print("test_level_1 passed")
