INF = float("inf")

V = ["S", "A", "B", "C", "D"]
E = [
    ("S", "A", 6),
    ("S", "B", 3),
    ("B", "A", -2),
    ("A", "C", 3),
    ("B", "D", 7),
    ("C", "D", -1),
]
V_CYCLE = ["S", "A", "B"]
E_CYCLE = [("S", "A", 2), ("A", "B", 2), ("B", "S", -5)]

my_trace = {
    1: [0, 6, 3, INF, INF],
    2: [0, 1, 3, 9, 10],
    3: [0, 1, 3, 4, 8],
    4: [0, 1, 3, 4, 3],
}


def _init_tables(vertices: list, source):
    dist = {v: INF for v in vertices}
    prev = {v: None for v in vertices}
    dist[source] = 0
    return dist, prev


def _has_improving_edge(dist: dict, edges: list[tuple]) -> bool:
    return any(dist[u] != INF and dist[u] + w < dist[v] for u, v, w in edges)


def bellman_ford(vertices: list, edges: list[tuple], source):
    dist, prev = _init_tables(vertices, source)
    history = [dist.copy()]
    for _ in range(1, len(vertices)):
        updated = dist.copy()
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < updated[v]:
                updated[v] = dist[u] + w
                prev[v] = u
        dist = updated
        history.append(dist.copy())
    if _has_improving_edge(dist, edges):
        raise ValueError("negative cycle reachable from source")
    return dist, prev, history


def build_path(prev: dict, target) -> list:
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = prev[curr]
    path.reverse()
    return path


def bellman_ford_early(vertices: list, edges: list[tuple], source):
    dist, prev = _init_tables(vertices, source)
    rounds = 0
    for _ in range(1, len(vertices)):
        rounds += 1
        changed = False
        updated = dist.copy()
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < updated[v]:
                updated[v] = dist[u] + w
                prev[v] = u
                changed = True
        dist = updated
        if not changed:
            return dist, prev, rounds
    if _has_improving_edge(dist, edges):
        raise ValueError("negative cycle reachable from source")
    return dist, prev, rounds


def raises_value_error(fn) -> bool:
    try:
        fn()
    except ValueError:
        return True
    return False


if __name__ == "__main__":
    dist, prev, history = bellman_ford(V, E, "S")
    rows = [[snapshot[v] for v in V] for snapshot in history]
    assert rows[1:] == [my_trace[k] for k in (1, 2, 3, 4)]
    for round_idx, row in enumerate(rows):
        formatted = [val if val != INF else "inf" for val in row]
        print(f"d({round_idx}): {formatted}")

    assert dist == {"S": 0, "A": 1, "B": 3, "C": 4, "D": 3}
    assert build_path(prev, "D") == ["S", "B", "A", "C", "D"]
    assert build_path(prev, "S") == ["S"]
    assert raises_value_error(lambda: bellman_ford(V_CYCLE, E_CYCLE, "S"))

    assert bellman_ford_early(V, E, "S")[0] == dist
    assert (
        bellman_ford_early(
            ["S", "A", "B", "C", "D", "E"], [("S", "A", 1), ("A", "B", 1)], "S"
        )[2]
        == 3
    )
    assert raises_value_error(lambda: bellman_ford_early(V_CYCLE, E_CYCLE, "S"))
    print("path to D:", " -> ".join(build_path(prev, "D")), "cost", dist["D"])
    print("all tests passed")
