GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E", "G"],
    "G": ["F"],
}


class Stack:
    def __init__(self):
        self._data: list = []

    def push(self, value) -> None:
        self._data.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def is_empty(self) -> bool:
        return len(self._data) == 0


def dfs_iterative(graph: dict[str, list[str]], start: str) -> list[str]:
    visited: set[str] = set()
    order: list[str] = []
    stack = Stack()
    stack.push(start)

    while not stack.is_empty():
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor in sorted(graph[node], reverse=True):
            if neighbor not in visited:
                stack.push(neighbor)

    return order


def dfs_recursive(
    graph: dict[str, list[str]],
    node: str,
    visited: list[str] | None = None,
) -> list[str]:
    if visited is None:
        visited = []
    visited.append(node)
    for neighbor in sorted(graph[node]):
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)
    return visited


if __name__ == "__main__":
    assert dfs_iterative(GRAPH, "A") == ["A", "B", "D", "E", "F", "C", "G"]
    assert dfs_iterative(GRAPH, "G") == ["G", "F", "C", "A", "B", "D", "E"]
    assert dfs_iterative(GRAPH, "A") == dfs_recursive(GRAPH, "A")

    print("DFS order from A:", " ".join(dfs_iterative(GRAPH, "A")))
    print("DFS order from G:", " ".join(dfs_iterative(GRAPH, "G")))
