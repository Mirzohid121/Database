GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E", "G"],
    "G": ["F"],
}


class Queue:
    def __init__(self):
        self._data: list = []
        self._head = 0

    def enqueue(self, value) -> None:
        self._data.append(value)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self._data[self._head]
        self._head += 1
        return value

    def is_empty(self) -> bool:
        return self._head >= len(self._data)


def bfs(graph: dict[str, list[str]], start: str):
    dist = {start: 0}
    parent: dict[str, str | None] = {start: None}
    visit_order: list[str] = []
    queue = Queue()
    queue.enqueue(start)

    while not queue.is_empty():
        node = queue.dequeue()
        visit_order.append(node)
        for neighbor in sorted(graph[node]):
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                parent[neighbor] = node
                queue.enqueue(neighbor)

    return visit_order, dist, parent


def shortest_path(graph: dict[str, list[str]], source: str, target: str) -> list[str] | None:
    _, _, parent = bfs(graph, source)
    if target not in parent:
        return None
    path: list[str] = []
    curr: str | None = target
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path


def print_shortest(graph: dict[str, list[str]], start: str, target: str) -> None:
    path = shortest_path(graph, start, target)
    if path is None:
        print(f"Shortest {start} -> {target}: no path")
        return
    print(f"Shortest {start} -> {target}: distance {len(path) - 1}, path {' -> '.join(path)}")


if __name__ == "__main__":
    assert shortest_path(GRAPH, "A", "G") == ["A", "C", "F", "G"]
    assert shortest_path(GRAPH, "D", "D") == ["D"]
    assert len(shortest_path(GRAPH, "D", "G") or []) == 5
    assert shortest_path({"X": ["Y"], "Y": ["X"], "Z": []}, "X", "Z") is None

    order, _, _ = bfs(GRAPH, "A")
    print("BFS order from A:", " ".join(order))
    print_shortest(GRAPH, "A", "G")
    print_shortest(GRAPH, "D", "G")
