def hanoi(n: int, source: str, spare: str, destination: str) -> list[tuple[int, str, str]]:
    moves: list[tuple[int, str, str]] = []

    def move_disks(count: int, src: str, aux: str, dst: str) -> None:
        if count <= 0:
            return
        move_disks(count - 1, src, dst, aux)
        moves.append((count, src, dst))
        move_disks(count - 1, aux, src, dst)

    move_disks(n, source, spare, destination)
    return moves


if __name__ == "__main__":
    assert hanoi(0, "A", "B", "C") == []
    assert hanoi(1, "A", "B", "C") == [(1, "A", "C")]
    assert len(hanoi(3, "A", "B", "C")) == 7
    assert len(hanoi(10, "A", "B", "C")) == (1 << 10) - 1
    for disk, src, dst in hanoi(3, "A", "B", "C"):
        print(f"Move disk {disk} from {src} to {dst}")
    print("all tests passed")
