def _sift_down_max(items: list, root: int, size: int) -> None:
    while True:
        largest = root
        left = 2 * root + 1
        right = left + 1
        if left < size and items[left] > items[largest]:
            largest = left
        if right < size and items[right] > items[largest]:
            largest = right
        if largest == root:
            return
        items[root], items[largest] = items[largest], items[root]
        root = largest


def heap_sort(items: list) -> list:
    n = len(items)
    for idx in range(n // 2 - 1, -1, -1):
        _sift_down_max(items, idx, n)
    for end in range(n - 1, 0, -1):
        items[0], items[end] = items[end], items[0]
        _sift_down_max(items, 0, end)
    return items


if __name__ == "__main__":
    import random

    assert heap_sort([]) == []
    assert heap_sort([1]) == [1]
    assert heap_sort([9, 7, 8, 3, 6, 5, 1, 2]) == [1, 2, 3, 5, 6, 7, 8, 9]
    rng = random.Random(7)
    data = [rng.random() for _ in range(10_000)]
    assert heap_sort(data[:]) == sorted(data)
    print("all tests passed")
