_MISSING = object()


class ChainNode:
    def __init__(self, key, value, next_node: "ChainNode | None" = None):
        self.key = key
        self.value = value
        self.next = next_node


class HashTable:
    def __init__(self, size: int = 8, max_load: float = 0.7):
        self.size = size
        self.count = 0
        self.max_load = max_load
        self.slots: list[ChainNode | None] = [None] * size
        self.moves = 0

    def _index(self, key) -> int:
        return hash(key) % self.size

    def get(self, key, default=None):
        node = self.slots[self._index(key)]
        while node is not None:
            if node.key == key:
                return node.value
            node = node.next
        return default

    def put(self, key, value) -> None:
        idx = self._index(key)
        node = self.slots[idx]
        while node is not None:
            if node.key == key:
                node.value = value
                return
            node = node.next
        self.slots[idx] = ChainNode(key, value, self.slots[idx])
        self.count += 1
        if self.load_factor() > self.max_load:
            self._resize(2 * self.size)

    def delete(self, key) -> bool:
        idx = self._index(key)
        prev = None
        node = self.slots[idx]
        while node is not None:
            if node.key == key:
                if prev is not None:
                    prev.next = node.next
                else:
                    self.slots[idx] = node.next
                self.count -= 1
                return True
            prev = node
            node = node.next
        return False

    def _resize(self, new_size: int) -> None:
        old_slots = self.slots
        self.size = new_size
        self.slots = [None] * new_size
        for head in old_slots:
            node = head
            while node is not None:
                nxt = node.next
                idx = self._index(node.key)
                node.next = self.slots[idx]
                self.slots[idx] = node
                self.moves += 1
                node = nxt

    def load_factor(self) -> float:
        return self.count / self.size

    def nodes_visited(self, key) -> int:
        steps = 0
        node = self.slots[self._index(key)]
        while node is not None:
            steps += 1
            if node.key == key:
                break
            node = node.next
        return steps

    def chain_lengths(self) -> list[int]:
        lengths = []
        for head in self.slots:
            length = 0
            node = head
            while node is not None:
                length += 1
                node = node.next
            lengths.append(length)
        return lengths

    def __contains__(self, key) -> bool:
        return self.get(key, _MISSING) is not _MISSING

    def __len__(self) -> int:
        return self.count


if __name__ == "__main__":
    book = HashTable()
    book.put("apple", 0.67)
    book.put("milk", 1.49)
    book.put("avocado", 1.49)
    assert book.get("avocado") == 1.49 and book.get("bread") is None
    assert "milk" in book
    book.put("milk", 1.59)
    assert book.get("milk") == 1.59 and len(book) == 3
    assert book.delete("apple") and not book.delete("apple") and "apple" not in book

    table = HashTable()
    for i in range(1000):
        table.put(f"key{i}", i)
    assert len(table) == 1000 and table.load_factor() <= 0.7
    assert all(table.get(f"key{i}") == i for i in range(1000))
    print("all tests passed")
