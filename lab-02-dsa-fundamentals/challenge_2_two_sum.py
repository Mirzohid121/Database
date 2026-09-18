def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    index_by_value: dict[int, int] = {}
    for idx, value in enumerate(nums):
        complement = target - value
        if complement in index_by_value:
            return index_by_value[complement], idx
        index_by_value[value] = idx
    raise ValueError("no two elements sum to target")


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([-4, 0, 5, 4], 0) == (0, 3)
    assert two_sum([0, 8, 0], 0) == (0, 2)
    try:
        two_sum([1, 2, 3], 10)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
    print("all tests passed")
