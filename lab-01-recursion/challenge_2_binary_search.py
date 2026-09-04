def binary_search(array: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    if high is None:
        high = len(array) - 1
    if low > high:
        return -1

    mid = low + (high - low) // 2
    if array[mid] == target:
        return mid
    if target < array[mid]:
        return binary_search(array, target, low, mid - 1)
    return binary_search(array, target, mid + 1, high)


if __name__ == "__main__":
    nums = [10, 20, 30, 40, 50, 60, 70]
    assert binary_search(nums, 10) == 0
    assert binary_search(nums, 40) == 3
    assert binary_search(nums, 70) == 6
    assert binary_search(nums, 35) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    print("all tests passed")
