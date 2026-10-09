_EMPTY = object()
_TOMBSTONE = object()


class LinearProbingTable:
    def __init__(self, size: int = 8, max_load: float = 0.7):
        self.size = size
        self.count = 0
        self.used = 0
        self.max_load = max_load
        self.keys = [_EMPTY] * size
        self.values = [None] * size

    def _probe(self, key):
        start = hash(key) % self.size
        for offset in range(self.size):
            yield (start + offset) % self.size

    def _find(self, key) -> tuple[int | None, int]:
        steps = 0
        for idx in self._probe(key):
            steps += 1
            slot_key = self.keys[idx]
            if slot_key is _EMPTY:
                return None, steps
            if slot_key is not _TOMBSTONE and slot_key == key:
                return idx, steps
        return None, steps

    def get(self, key, default=None):
        idx, _ = self._find(key)
        return default if idx is None else self.values[idx]

    def put(self, key, value) -> None:
        idx, _ = self._find(key)
        if idx is not None:
            self.values[idx] = value
            return
        if self.count == self.size:
            self._resize(2 * self.size)
        for slot in self._probe(key):
            if self.keys[slot] is _EMPTY or self.keys[slot] is _TOMBSTONE:
                if self.keys[slot] is _EMPTY:
                    self.used += 1
                self.keys[slot] = key
                self.values[slot] = value
                self.count += 1
                break
        if self.used / self.size > self.max_load:
            self._resize(2 * self.size)

    def delete(self, key) -> bool:
        idx, _ = self._find(key)
        if idx is None:
            return False
        self.keys[idx] = _TOMBSTONE
        self.values[idx] = None
        self.count -= 1
        return True

    def _resize(self, new_size: int) -> None:
        active_items = [
            (k, v)
            for k, v in zip(self.keys, self.values)
            if k is not _EMPTY and k is not _TOMBSTONE
        ]
        self.__init__(new_size, self.max_load)
        for k, v in active_items:
            self.put(k, v)

    def probes(self, key) -> int:
        return self._find(key)[1]

    def __len__(self) -> int:
        return self.count


if __name__ == "__main__":
    t = LinearProbingTable(size=4)
    for i in range(100):
        t.put(i, str(i))
    assert len(t) == 100 and all(t.get(i) == str(i) for i in range(100))
    for i in range(0, 100, 2):
        assert t.delete(i)
    assert t.get(0) is None and all(t.get(i) == str(i) for i in range(1, 100, 2))
    t.put(1, "one")
    assert t.get(1) == "one" and len(t) == 50

    chain_test = LinearProbingTable(size=8, max_load=1.0)
    for k in (0, 8, 16):
        chain_test.put(k, k)
    chain_test.delete(8)
    assert chain_test.get(16) == 16
    print("all tests passed")
