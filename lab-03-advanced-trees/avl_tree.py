class AVLNode:
    def __init__(self, key: int):
        self.key = key
        self.left: AVLNode | None = None
        self.right: AVLNode | None = None
        self.height = 0


def node_height(node: AVLNode | None) -> int:
    return node.height if node is not None else -1


def update_height(node: AVLNode) -> None:
    node.height = 1 + max(node_height(node.left), node_height(node.right))


def balance_factor(node: AVLNode | None) -> int:
    if node is None:
        return 0
    return node_height(node.left) - node_height(node.right)


def rotate_left(node: AVLNode) -> AVLNode:
    pivot = node.right
    assert pivot is not None
    node.right = pivot.left
    pivot.left = node
    update_height(node)
    update_height(pivot)
    return pivot


def rotate_right(node: AVLNode) -> AVLNode:
    pivot = node.left
    assert pivot is not None
    node.left = pivot.right
    pivot.right = node
    update_height(node)
    update_height(pivot)
    return pivot


def rebalance(node: AVLNode) -> AVLNode:
    update_height(node)
    bf = balance_factor(node)
    if bf > 1:
        if balance_factor(node.left) < 0:
            assert node.left is not None
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if bf < -1:
        if balance_factor(node.right) > 0:
            assert node.right is not None
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


def insert(node: AVLNode | None, key: int) -> AVLNode:
    if node is None:
        return AVLNode(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node
    return rebalance(node)


def delete(node: AVLNode | None, key: int) -> AVLNode | None:
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.key = successor.key
        node.right = delete(node.right, successor.key)
    return rebalance(node)


def shape(node: AVLNode | None) -> str:
    if node is None:
        return "-"
    if node.left is None and node.right is None:
        return str(node.key)
    return f"{node.key}({shape(node.left)}, {shape(node.right)})"


def is_avl(node: AVLNode | None) -> bool:
    if node is None:
        return True
    return (
        abs(balance_factor(node)) <= 1
        and is_avl(node.left)
        and is_avl(node.right)
    )


def min_nodes(h: int) -> int:
    curr, nxt = 1, 2
    for _ in range(h):
        curr, nxt = nxt, curr + nxt + 1
    return curr


def max_height(n: int) -> int:
    h = 0
    while min_nodes(h + 1) <= n:
        h += 1
    return h


def build(keys) -> AVLNode | None:
    root = None
    for k in keys:
        root = insert(root, k)
    return root


if __name__ == "__main__":
    root = build([10, 20, 30, 40, 50, 25])
    assert root is not None
    assert shape(root) == "30(20(10, 25), 40(-, 50))" and root.height == 2
    assert shape(build([3, 2, 1])) == "2(1, 3)"
    assert shape(build([1, 3, 2])) == "2(1, 3)"
    assert [min_nodes(i) for i in range(9)] == [1, 2, 4, 7, 12, 20, 33, 54, 88]
    assert max_height(20) == 5
    assert max_height(1_000_000) == 27

    big = build(range(8000))
    assert big is not None and big.height == 12 and is_avl(big)
    for k in range(0, 8000, 2):
        big = delete(big, k)
    assert is_avl(big)
    print("all tests passed")
