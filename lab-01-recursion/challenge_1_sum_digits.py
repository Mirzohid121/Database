def sum_digits(n: int) -> int:
    if n < 0:
        n = -n
    if n < 10:
        return n
    return (n % 10) + sum_digits(n // 10)


if __name__ == "__main__":
    assert sum_digits(0) == 0
    assert sum_digits(7) == 7
    assert sum_digits(1234) == 10
    assert sum_digits(9045) == 18
    assert sum_digits(-528) == 15
    print("all tests passed")
