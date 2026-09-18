import ctypes


class DynamicArray:
    def __init__(self, capacity: int = 1):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._size = 0
        self._capacity = capacity
        self._buffer = self._allocate(capacity)

    @staticmethod
    def _allocate(capacity: int):
        return (capacity * ctypes.py_object)()

    def _validate_index(self, index: int) -> None:
        if not 0 <= index < self._size:
            raise IndexError("index out of range")

    def _resize(self, new_capacity: int) -> None:
        new_buffer = self._allocate(new_capacity)
        for i in range(self._size):
            new_buffer[i] = self._buffer[i]
        self._buffer = new_buffer
        self._capacity = new_capacity

    def append(self, value) -> None:
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._buffer[self._size] = value
        self._size += 1

    def get(self, index: int):
        self._validate_index(index)
        return self._buffer[index]

    def set(self, index: int, value) -> None:
        self._validate_index(index)
        self._buffer[index] = value

    def pop(self):
        if self._size == 0:
            raise IndexError("pop from empty dynamic array")
        value = self._buffer[self._size - 1]
        self._size -= 1
        return value

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    arr = DynamicArray(capacity=2)
    arr.append("a")
    arr.append("b")
    arr.append("c")
    assert len(arr) == 3 and arr._capacity == 4
    assert arr.get(2) == "c"
    arr.set(0, "z")
    assert arr.get(0) == "z"
    for i in range(100):
        arr.append(i)
    assert arr._capacity == 128 and arr.get(102) == 99
    assert arr.pop() == 99 and len(arr) == 102
    for bad in (-1, len(arr)):
        try:
            arr.get(bad)
            raise AssertionError("expected IndexError")
        except IndexError:
            pass
    print("all tests passed")
