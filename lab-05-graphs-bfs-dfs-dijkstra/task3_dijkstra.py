import heapq

INF = float("inf")
EDGES = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3),
]


def build_graph(edges: list[tuple[str, str, int]]) -> dict[str, list[tuple[str, int]]]:
    graph: dict[str, list[tuple[str, int]]] = {}
    for u, v, weight in edges:
        graph.setdefault(u, []).append((v, weight))
        graph.setdefault(v, []).append((u, weight))
    return graph


def format_distances(dist: dict[str, float]) -> str:
    return " ".join(
        f"{node}={'INF' if value == INF else value}"
        for node, value in sorted(dist.items())
    )


def dijkstra_trace(
    graph: dict[str, list[tuple[str, int]]],
    source: str,
    verbose: bool = False,
):
    dist = {node: INF for node in graph}
    prev: dict[str, str | None] = {node: None for node in graph}
    settled: set[str] = set()
    dist[source] = 0

    if verbose:
        print(f"{'init':<12} | {format_distances(dist)}")

    while True:
        frontier = [node for node in graph if node not in settled and dist[node] < INF]
        if not frontier:
            break
        u = min(frontier, key=lambda node: (dist[node], node))
        settled.add(u)
        for v, weight in graph[u]:
            if v not in settled and dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                prev[v] = u
        if verbose:
            print(f"settle {u} ({dist[u]}) | {format_distances(dist)}")

    return dist, prev


def dijkstra(graph: dict[str, list[tuple[str, int]]], source: str):
    dist = {node: INF for node in graph}
    prev: dict[str, str | None] = {node: None for node in graph}
    dist[source] = 0
    heap: list[tuple[float, str]] = [(0, source)]
    settled: set[str] = set()

    while heap:
        curr_dist, u = heapq.heappop(heap)
        if u in settled:
            continue
        settled.add(u)
        for v, weight in graph[u]:
            candidate = curr_dist + weight
            if v not in settled and candidate < dist[v]:
                dist[v] = candidate
                prev[v] = u
                heapq.heappush(heap, (candidate, v))

    return dist, prev


def path_to(prev: dict[str, str | None], target: str) -> list[str]:
    path: list[str] = []
    curr: str | None = target
    while curr is not None:
        path.append(curr)
        curr = prev[curr]
    path.reverse()
    return path


if __name__ == "__main__":
    graph = build_graph(EDGES)
    source = "A"
    dist, prev = dijkstra_trace(graph, source, verbose=True)
    assert dijkstra(graph, source) == (dist, prev)
    assert dist == {"A": 0, "B": 3, "C": 2, "D": 8, "E": 10, "F": 13}
    assert path_to(prev, "F") == ["A", "C", "B", "D", "E", "F"]
    for node in sorted(graph):
        if node == source:
            continue
        if dist[node] == INF:
            print(f"{source} to {node}: no path")
        else:
            print(f"{source} to {node}: cost {dist[node]}: {' -> '.join(path_to(prev, node))}")
