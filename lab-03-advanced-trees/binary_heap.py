def push(heap: list, value) -> None:
    heap.append(value)
    idx = len(heap) - 1
    while idx > 0:
        parent = (idx - 1) // 2
        if heap[idx] >= heap[parent]:
            break
        heap[idx], heap[parent] = heap[parent], heap[idx]
        idx = parent


def sift_down(heap: list, idx: int, size: int) -> None:
    while True:
        smallest = idx
        left = 2 * idx + 1
        right = left + 1
        if left < size and heap[left] < heap[smallest]:
            smallest = left
        if right < size and heap[right] < heap[smallest]:
            smallest = right
        if smallest == idx:
            return
        heap[idx], heap[smallest] = heap[smallest], heap[idx]
        idx = smallest


def pop(heap: list):
    if not heap:
        raise IndexError("pop from empty heap")
    top = heap[0]
    last = heap.pop()
    if heap:
        heap[0] = last
        sift_down(heap, 0, len(heap))
    return top


def heapify(items: list) -> None:
    for idx in range(len(items) // 2 - 1, -1, -1):
        sift_down(items, idx, len(items))


def is_min_heap(items: list) -> bool:
    return all(items[(i - 1) // 2] <= items[i] for i in range(1, len(items)))


if __name__ == "__main__":
    import random

    assert is_min_heap([1, 3, 2, 7, 4, 5])
    assert is_min_heap([1, 2, 3, 2, 5])

    sample = [5, 3, 8, 1, 2]
    heapify(sample)
    assert sample == [1, 2, 8, 3, 5]

    rng = random.Random(42)
    h: list[int] = []
    values = [rng.randint(0, 100) for _ in range(500)]
    for val in values:
        push(h, val)
    assert is_min_heap(h)
    assert [pop(h) for _ in range(len(values))] == sorted(values)
    print("all tests passed")
