def stats(*args: int) -> list:
    """
    Функція stats(*numbers): словник з min, max, sum, average
    !Without using functions min/max/sum
    """

    # init result values
    _min: int | None = None
    _max: int | None = None
    _sum: int = 0
    _average: float = 0

    for number in args:
        if _min is None or _min > number:
            _min = number

        if _max is None or _max < number:
            _max = number

        _sum += number

    # we dont need to process avarage every for-loop iteration
    _average = _sum / len(args)  # WILL BE FLOAT

    return [_min, _max, _sum, _average]


def test(input: list[int], expected_output: list, test_num: int = 0) -> bool:
    output: list | None = None

    try:
        output = stats(*input)
        assert output == expected_output

        print(f"[{test_num}] Test passed.")
    except AssertionError:
        print(
            f"[{test_num}] Test failed!\n  Input data: {input}\n  Output data: {
                output
            }\n  Expected output: {expected_output}"
        )


if __name__ == "__main__":
    # some tests
    test_input = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [9, 8, 7, 6, 5, 4, 3, 2, 1],
        [-2, -6, 2, -4, 11, 37],
    ]

    test_exp_output = [[1, 9, 45, 5], [1, 9, 45, 5], [-6, 37, 38, 38 / 6]]

    for test_num in range(len(test_input)):
        test(test_input[test_num], test_exp_output[test_num], test_num=test_num)
