import random
import time

from task1_bellman_ford import INF, bellman_ford, raises_value_error

E4 = [(0, 1, 3), (0, 2, 5), (1, 2, -2), (2, 3, 2), (3, 0, 4)]


def floyd_warshall(n: int, edges: list[tuple[int, int, int]]):
    dist = [[INF] * n for _ in range(n)]
    nxt: list[list[int | None]] = [[None] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            nxt[u][v] = v

    for k in range(n):
        for i in range(n):
            if dist[i][k] == INF:
                continue
            for j in range(n):
                if dist[k][j] == INF:
                    continue
                candidate = dist[i][k] + dist[k][j]
                if candidate < dist[i][j]:
                    dist[i][j] = candidate
                    nxt[i][j] = nxt[i][k]

    if any(dist[i][i] < 0 for i in range(n)):
        raise ValueError("negative cycle detected")
    return dist, nxt


def fw_path(nxt: list[list[int | None]], i: int, j: int) -> list[int]:
    if nxt[i][j] is None:
        return []
    path = [i]
    curr = i
    while curr != j:
        next_hop = nxt[curr][j]
        assert next_hop is not None
        curr = next_hop
        path.append(curr)
    return path


def all_pairs_bf(n: int, edges: list[tuple[int, int, int]]) -> list[list]:
    vertices = list(range(n))
    matrix = []
    for src in vertices:
        dist, _, _ = bellman_ford(vertices, edges, src)
        matrix.append([dist[v] for v in vertices])
    return matrix


def random_graph(n: int, m: int, seed: int = 0) -> list[tuple[int, int, int]]:
    rng = random.Random(seed)
    potential = [rng.randint(0, 10) for _ in range(n)]
    edges: dict[tuple[int, int], int] = {}
    while len(edges) < m:
        u, v = rng.sample(range(n), 2)
        edges[(u, v)] = rng.randint(1, 9) + potential[u] - potential[v]
    return [(u, v, w) for (u, v), w in edges.items()]


if __name__ == "__main__":
    dist_mat, nxt_mat = floyd_warshall(4, E4)
    assert dist_mat == [[0, 3, 1, 3], [4, 0, -2, 0], [6, 9, 0, 2], [4, 7, 5, 0]]
    for row in dist_mat:
        print(row)
    assert fw_path(nxt_mat, 3, 2) == [3, 0, 1, 2]

    d3, n3 = floyd_warshall(3, [(0, 1, 1)])
    assert fw_path(n3, 1, 0) == [] and d3[1][0] == INF
    assert raises_value_error(
        lambda: floyd_warshall(3, [(0, 1, 2), (1, 2, 2), (2, 0, -5)])
    )
    for n_val, m_val, seed in ((12, 40, 7), (15, 60, 3)):
        g = random_graph(n_val, m_val, seed)
        assert floyd_warshall(n_val, g)[0] == all_pairs_bf(n_val, g)
    print("path 3 -> 2:", fw_path(nxt_mat, 3, 2), "cost", dist_mat[3][2])
    print("all tests passed")

    n, m = 60, 500
    large_graph = random_graph(n, m, seed=11)
    t0 = time.time()
    bf_matrix = all_pairs_bf(n, large_graph)
    t_bf = time.time() - t0
    t0 = time.time()
    fw_matrix, _ = floyd_warshall(n, large_graph)
    t_fw = time.time() - t0
    print(f"\nn={n}, m={m}")
    print(f"n x Bellman-Ford : {t_bf:.3f} s   (about n^2*m = {n * n * m:,} edge relaxations)")
    print(f"Floyd-Warshall   : {t_fw:.3f} s   (about n^3   = {n ** 3:,} steps)")
    print("same answer:", bf_matrix == fw_matrix)
