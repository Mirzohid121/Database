class MinStack:
    def __init__(self):
        self._values: list = []
        self._min_history: list = []

    def push(self, value) -> None:
        self._values.append(value)
        current_min = value if not self._min_history else min(value, self._min_history[-1])
        self._min_history.append(current_min)

    def pop(self):
        if not self._values:
            raise IndexError("pop from empty stack")
        self._min_history.pop()
        return self._values.pop()

    def top(self):
        if not self._values:
            raise IndexError("top of empty stack")
        return self._values[-1]

    def get_min(self):
        if not self._min_history:
            raise IndexError("min of empty stack")
        return self._min_history[-1]

    def __len__(self) -> int:
        return len(self._values)


if __name__ == "__main__":
    s = MinStack()
    for x in (3, 5, 2):
        s.push(x)
    assert s.get_min() == 2
    assert s.pop() == 2
    assert s.get_min() == 3 and s.top() == 5
    s.push(3)
    assert s.pop() == 3
    assert s.get_min() == 3
    s.pop()
    s.pop()
    assert len(s) == 0
    try:
        s.pop()
        raise AssertionError("expected IndexError")
    except IndexError:
        pass
    print("all tests passed")
