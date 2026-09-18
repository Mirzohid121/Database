class Node:
    def __init__(self, val, left: "Node | None" = None, right: "Node | None" = None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(
    root: Node | None,
    low: float = float("-inf"),
    high: float = float("inf"),
) -> bool:
    if root is None:
        return True
    if not (low < root.val < high):
        return False
    return is_valid_bst(root.left, low, root.val) and is_valid_bst(
        root.right, root.val, high
    )


if __name__ == "__main__":
    assert not is_valid_bst(Node(5, Node(1), Node(8, Node(4), Node(9))))
    assert is_valid_bst(Node(5, Node(1), Node(8, Node(6), Node(9))))
    assert is_valid_bst(None)
    assert is_valid_bst(Node(1))
    assert not is_valid_bst(Node(2, Node(2)))
    print("all tests passed")
