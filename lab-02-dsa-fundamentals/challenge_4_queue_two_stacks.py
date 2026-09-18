class QueueFromStacks:
    def __init__(self):
        self._inbox: list = []
        self._outbox: list = []

    def _transfer(self) -> None:
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())

    def enqueue(self, value) -> None:
        self._inbox.append(value)

    def dequeue(self):
        self._transfer()
        if not self._outbox:
            raise IndexError("dequeue from empty queue")
        return self._outbox.pop()

    def peek(self):
        self._transfer()
        if not self._outbox:
            raise IndexError("peek from empty queue")
        return self._outbox[-1]

    def __len__(self) -> int:
        return len(self._inbox) + len(self._outbox)


if __name__ == "__main__":
    q = QueueFromStacks()
    for x in (1, 2, 3):
        q.enqueue(x)
    assert q.peek() == 1
    assert q.dequeue() == 1
    q.enqueue(4)
    assert [q.dequeue() for _ in range(3)] == [2, 3, 4]
    assert len(q) == 0
    try:
        q.dequeue()
        raise AssertionError("expected IndexError")
    except IndexError:
        pass
    print("all tests passed")
