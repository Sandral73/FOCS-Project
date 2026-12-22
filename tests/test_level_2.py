import src.level_2 as lv2


def test_check_date_format():
    sample_dates = [
        "2023-10-02",
        "2023-13-02",
        "2023-10-2",
        "2023-1-02",
        "1000-01-01",
        "20-10-02",
        "2023-02-29",
    ]
    expected_output = [True, False, False, False, True, False, False]

    for i in range(len(sample_dates)):
        assert lv2.check_valid_date(sample_dates[i]) == expected_output[i], (
            "check_date_format failed"
        )


if __name__ == "__main__":
    test_check_date_format()

    print("test_level_2 passed")
