import heapq
import itertools


def top_k(stream, k: int) -> list:
    if k <= 0:
        return []
    min_heap: list = []
    for item in stream:
        if len(min_heap) < k:
            heapq.heappush(min_heap, item)
        elif item > min_heap[0]:
            heapq.heapreplace(min_heap, item)
    return sorted(min_heap, reverse=True)


def k_way_merge(sorted_lists: list[list]) -> list:
    heap = [
        (lst[0], list_idx, 0)
        for list_idx, lst in enumerate(sorted_lists)
        if lst
    ]
    heapq.heapify(heap)
    merged = []
    while heap:
        val, list_idx, elem_idx = heapq.heappop(heap)
        merged.append(val)
        next_idx = elem_idx + 1
        if next_idx < len(sorted_lists[list_idx]):
            heapq.heappush(heap, (sorted_lists[list_idx][next_idx], list_idx, next_idx))
    return merged


def running_median(stream):
    lower_max: list = []
    upper_min: list = []
    for val in stream:
        heapq.heappush(lower_max, -val)
        heapq.heappush(upper_min, -heapq.heappop(lower_max))
        if len(upper_min) > len(lower_max):
            heapq.heappush(lower_max, -heapq.heappop(upper_min))
        if len(lower_max) > len(upper_min):
            yield -lower_max[0]
        else:
            yield (-lower_max[0] + upper_min[0]) / 2


class PriorityQueue:
    _TOMBSTONE = object()

    def __init__(self):
        self._heap: list = []
        self._entry_map: dict = {}
        self._seq = itertools.count()

    def push(self, item, priority) -> None:
        if item in self._entry_map:
            self._entry_map.pop(item)[2] = self._TOMBSTONE
        entry = [priority, next(self._seq), item]
        self._entry_map[item] = entry
        heapq.heappush(self._heap, entry)

    def change_priority(self, item, priority) -> None:
        self.push(item, priority)

    def pop(self):
        while self._heap:
            priority, _, item = heapq.heappop(self._heap)
            if item is not self._TOMBSTONE:
                del self._entry_map[item]
                return item, priority
        raise IndexError("pop from empty priority queue")

    def __len__(self) -> int:
        return len(self._entry_map)


if __name__ == "__main__":
    import random

    rng = random.Random(123)
    data = [rng.randint(0, 10**6) for _ in range(10_000)]
    assert top_k(data, 100) == sorted(data, reverse=True)[:100]
    assert k_way_merge([[1, 4, 9], [2, 3], [], [0, 10]]) == [0, 1, 2, 3, 4, 9, 10]
    assert list(running_median([5, 15, 1, 3])) == [5, 10, 5, 4]

    pq = PriorityQueue()
    for job, prio in [("a", 5), ("b", 1), ("c", 3)]:
        pq.push(job, prio)
    pq.change_priority("a", 0)
    assert [pq.pop() for _ in range(3)] == [("a", 0), ("b", 1), ("c", 3)]
    assert len(pq) == 0
    print("all tests passed")
