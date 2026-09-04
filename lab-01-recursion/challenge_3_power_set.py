def power_set(items: list) -> list[list]:
    if not items:
        return [[]]
    rest = power_set(items[1:])
    head = items[0]
    return rest + [[head] + subset for subset in rest]


if __name__ == "__main__":
    assert power_set([]) == [[]]
    assert power_set([1, 2]) == [[], [2], [1], [1, 2]]
    assert len(power_set([1, 2, 3, 4])) == 16
    assert sorted(power_set(["a", "b", "c"])) == sorted([
        [], ["a"], ["b"], ["c"], ["a", "b"], ["a", "c"], ["b", "c"], ["a", "b", "c"]
    ])
    print("all tests passed")
