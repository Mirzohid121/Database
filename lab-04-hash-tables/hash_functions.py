import hashlib

PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
    43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101,
)


def hash_a(text: str, size: int = 10) -> int:
    return 1


def hash_b(text: str, size: int = 10) -> int:
    return len(text) % size


def hash_c(text: str, size: int = 10) -> int:
    if not text:
        return 0
    return (ord(text[0].lower()) - ord("a")) % size


def hash_d(text: str, size: int = 10) -> int:
    total = sum(PRIMES[ord(ch) - ord("a")] for ch in text.lower() if "a" <= ch <= "z")
    return total % size


def hash_poly(text: str, size: int = 10, base: int = 31) -> int:
    value = 0
    for ch in text:
        value = (value * base + ord(ch)) % size
    return value


def hash_sha256(text: str, size: int = 10) -> int:
    digest = hashlib.sha256(text.encode("utf-8")).digest()[:8]
    return int.from_bytes(digest, "big") % size


def is_consistent(fn, samples: tuple[str, ...] = ("apple", "Esther", "AAA")) -> bool:
    return all(fn(s) == fn(s) for s in samples)


def quality(fn, keys: list[str], size: int) -> tuple[int, int, float]:
    buckets = [0] * size
    for key in keys:
        buckets[fn(key, size)] += 1
    used = sum(1 for count in buckets if count > 0)
    avg_nodes = sum(c * (c + 1) / 2 for c in buckets) / len(keys)
    return used, max(buckets), round(avg_nodes, 1)


if __name__ == "__main__":
    import random
    import string

    exercises = {
        "5.5": (
            ["Esther", "Ben", "Bob", "Dan"],
            {
                "A": [1, 1, 1, 1],
                "B": [6, 3, 3, 3],
                "C": [4, 1, 1, 3],
                "D": [0, 7, 3, 2],
            },
        ),
        "5.6": (
            ["A", "AA", "AAA", "AAAA"],
            {
                "A": [1, 1, 1, 1],
                "B": [1, 2, 3, 4],
                "C": [0, 0, 0, 0],
                "D": [2, 4, 6, 8],
            },
        ),
        "5.7": (
            ["Maus", "Fun Home", "Watchmen"],
            {"A": [1, 1, 1], "B": [4, 8, 8], "C": [2, 5, 2], "D": [3, 7, 5]},
        ),
    }
    hash_fns = {"A": hash_a, "B": hash_b, "C": hash_c, "D": hash_d}
    for ex, (keys, expected) in exercises.items():
        for name, fn in hash_fns.items():
            slots = [fn(k) for k in keys]
            assert slots == expected[name], (ex, name, slots)
            tag = "  (no collisions)" if len(set(slots)) == len(slots) else ""
            print(f"{ex} {name}: {slots}{tag}")

    assert hash_d("bag") == hash_d("gab") == 2 and hash_d("cab") == 0
    assert hash_b("abc") == hash_b("xyz")

    rng = random.Random(0)
    names = [
        "".join(rng.choices(string.ascii_lowercase, k=rng.randint(4, 12)))
        for _ in range(5000)
    ]
    print(f"\n{'function':<10} {'used':>5} {'longest':>8} {'nodes/lookup':>13}")
    for label, fn in (
        ("A", hash_a),
        ("B", hash_b),
        ("C", hash_c),
        ("D", hash_d),
        ("poly", hash_poly),
        ("sha256", hash_sha256),
    ):
        assert is_consistent(fn)
        used, longest, per_lookup = quality(fn, names, 1000)
        print(f"{label:<10} {used:>5} {longest:>8} {per_lookup:>13}")
