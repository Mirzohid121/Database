def check_voter(voted: set[str], name: str) -> str:
    if name in voted:
        return "kick them out!"
    voted.add(name)
    return "let them vote!"


def first_duplicate(items: list):
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None


class PageCache:
    def __init__(self, fetch):
        self.fetch = fetch
        self.cache: dict = {}
        self.hits = 0
        self.misses = 0

    def get_page(self, url: str):
        if url in self.cache:
            self.hits += 1
            return self.cache[url]
        self.misses += 1
        data = self.fetch(url)
        self.cache[url] = data
        return data


class _CacheNode:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev: _CacheNode | None = None
        self.next: _CacheNode | None = None


class LRUCache:
    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.map: dict = {}
        self.head = _CacheNode()
        self.tail = _CacheNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _unlink(self, node: _CacheNode) -> None:
        assert node.prev is not None and node.next is not None
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_front(self, node: _CacheNode) -> None:
        first = self.head.next
        assert first is not None
        node.prev = self.head
        node.next = first
        first.prev = node
        self.head.next = node

    def get(self, key, default=None):
        node = self.map.get(key)
        if node is None:
            return default
        self._unlink(node)
        self._push_front(node)
        return node.value

    def put(self, key, value) -> None:
        if key in self.map:
            node = self.map[key]
            node.value = value
            self._unlink(node)
            self._push_front(node)
            return
        if len(self.map) == self.capacity:
            lru = self.tail.prev
            assert lru is not None and lru is not self.head
            self._unlink(lru)
            del self.map[lru.key]
        node = _CacheNode(key, value)
        self.map[key] = node
        self._push_front(node)

    def __contains__(self, key) -> bool:
        return key in self.map


def zipf_requests(n_pages: int, n_requests: int, rng) -> list[int]:
    return rng.choices(
        range(1, n_pages + 1),
        weights=[1 / i for i in range(1, n_pages + 1)],
        k=n_requests,
    )


def lru_hit_rate(requests: list[int], capacity: int) -> float:
    cache = LRUCache(capacity)
    hits = 0
    for url in requests:
        if url in cache:
            hits += 1
            cache.get(url)
        else:
            cache.put(url, f"page {url}")
    return hits / len(requests)


if __name__ == "__main__":
    import random

    voted: set[str] = set()
    assert check_voter(voted, "tom") == "let them vote!"
    assert check_voter(voted, "mike") == "let them vote!"
    assert check_voter(voted, "mike") == "kick them out!"

    assert first_duplicate([3, 1, 4, 1, 5, 9, 4]) == 1
    assert first_duplicate([1, 2, 3]) is None
    assert first_duplicate([]) is None

    lru = LRUCache(2)
    lru.put("a", 1)
    lru.put("b", 2)
    assert lru.get("a") == 1
    lru.put("c", 3)
    assert "b" not in lru and lru.get("a") == 1 and lru.get("c") == 3
    lru.put("a", 10)
    assert lru.get("a") == 10

    assert (80 * 1 + 20 * 40) / 100 == 8.8

    rng = random.Random(42)
    requests = zipf_requests(200, 5000, rng)
    pc = PageCache(lambda url: f"page {url}")
    for url in requests:
        pc.get_page(url)
    print(
        f"unbounded cache: {pc.misses} server calls, hit rate {pc.hits / len(requests):.0%}"
    )
    for cap in (20, 50):
        print(f"LRU cache of {cap} pages: hit rate {lru_hit_rate(requests, cap):.0%}")
