def _find_bound(nums: list[int], target: int, find_first: bool) -> int:
    low, high = 0, len(nums) - 1
    result = -1
    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] < target:
            low = mid + 1
        elif nums[mid] > target:
            high = mid - 1
        else:
            result = mid
            if find_first:
                high = mid - 1
            else:
                low = mid + 1
    return result


def search_range(nums: list[int], target: int) -> tuple[int, int]:
    first = _find_bound(nums, target, True)
    if first == -1:
        return -1, -1
    return first, _find_bound(nums, target, False)


if __name__ == "__main__":
    assert search_range([5, 7, 7, 8, 8, 8, 10], 8) == (3, 5)
    assert search_range([5, 7, 7, 8, 8, 8, 10], 6) == (-1, -1)
    assert search_range([5, 7, 7, 8, 8, 8, 10], 10) == (6, 6)
    assert search_range([2, 2, 2], 2) == (0, 2)
    assert search_range([], 1) == (-1, -1)
    print("all tests passed")
