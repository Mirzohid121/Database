import random

from hash_table_chaining import HashTable
from open_addressing import LinearProbingTable

SLOTS = 4096


def chaining_costs(alpha: float, rng: random.Random) -> tuple[float, float, int]:
    table = HashTable(size=SLOTS, max_load=float("inf"))
    keys = rng.sample(range(10**9), int(alpha * SLOTS))
    for key in keys:
        table.put(key, key)
    absent = [-k - 1 for k in keys[:2000]]
    present_avg = sum(table.nodes_visited(k) for k in keys) / len(keys)
    absent_avg = sum(table.nodes_visited(k) for k in absent) / len(absent)
    return present_avg, absent_avg, max(table.chain_lengths())


def linear_probing_absent(alpha: float, rng: random.Random) -> float:
    table = LinearProbingTable(size=SLOTS, max_load=1.0)
    for key in rng.sample(range(10**9), int(alpha * SLOTS)):
        table.put(key, key)
    absent = [rng.randrange(10**9, 2 * 10**9) for _ in range(2000)]
    return sum(table.probes(k) - 1 for k in absent) / len(absent)


def resize_moves(threshold: float, n: int = 100_000) -> tuple[int, float, int, float]:
    table = HashTable(size=8, max_load=threshold)
    keys = [f"item{i}" for i in range(n)]
    for key in keys:
        table.put(key, key)
    sampled = keys[::10]
    per_lookup = sum(table.nodes_visited(k) for k in sampled) / len(sampled)
    return table.size, table.load_factor(), table.moves, per_lookup


if __name__ == "__main__":
    rng = random.Random(7)
    print(f"{'alpha':>6} {'present':>8} {'1+a/2':>6} {'absent':>7} {'longest':>8}")
    for alpha in (0.25, 0.5, 0.7, 0.9, 1, 1.5, 2, 3):
        present, missing, longest = chaining_costs(alpha, rng)
        assert abs(present - (1 + alpha / 2)) < 0.15
        assert abs(missing - alpha) < 0.15
        print(
            f"{alpha:>6} {present:>8.2f} {1 + alpha / 2:>6.2f} {missing:>7.2f} {longest:>8}"
        )

    lp_probes = linear_probing_absent(0.9, rng)
    ch_nodes = chaining_costs(0.9, rng)[1]
    print(
        f"\nlinear probing vs chaining, absent key at alpha 0.9: "
        f"{lp_probes:.1f} probes vs {ch_nodes:.2f} nodes"
    )

    print(
        f"\n{'resize >':>8} {'slots':>8} {'load':>6} {'moves':>8} {'moves/item':>11} {'nodes/lookup':>13}"
    )
    for threshold in (0.5, 0.7, 1, 2, 4):
        size, load, moves, per_lookup = resize_moves(threshold)
        assert moves / 100_000 < 2
        print(
            f"{threshold:>8} {size:>8} {load:>6.2f} {moves:>8} {moves / 100_000:>11.2f} {per_lookup:>13.2f}"
        )
