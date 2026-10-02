class Node:
    def __init__(self, key: int, left: "Node | None" = None, right: "Node | None" = None):
        self.key = key
        self.left = left
        self.right = right


def search(root: Node | None, key: int) -> Node | None:
    curr = root
    while curr is not None:
        if key == curr.key:
            return curr
        curr = curr.left if key < curr.key else curr.right
    return None


def insert(root: Node | None, key: int) -> Node:
    if root is None:
        return Node(key)
    curr = root
    while True:
        if key < curr.key:
            if curr.left is None:
                curr.left = Node(key)
                return root
            curr = curr.left
        elif key > curr.key:
            if curr.right is None:
                curr.right = Node(key)
                return root
            curr = curr.right
        else:
            return root


def delete(root: Node | None, key: int) -> Node | None:
    if root is None:
        return None
    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        successor = root.right
        while successor.left is not None:
            successor = successor.left
        root.key = successor.key
        root.right = delete(root.right, successor.key)
    return root


def inorder(root: Node | None) -> list[int]:
    values: list[int] = []
    stack: list[Node] = []
    curr = root
    while curr is not None or stack:
        while curr is not None:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        values.append(curr.key)
        curr = curr.right
    return values


def height(root: Node | None) -> int:
    if root is None:
        return -1
    max_depth = -1
    level = [root]
    while level:
        max_depth += 1
        next_level = []
        for node in level:
            if node.left is not None:
                next_level.append(node.left)
            if node.right is not None:
                next_level.append(node.right)
        level = next_level
    return max_depth


def is_valid_bst(
    root: Node | None,
    low: float = float("-inf"),
    high: float = float("inf"),
) -> bool:
    if root is None:
        return True
    if not (low < root.key < high):
        return False
    return is_valid_bst(root.left, low, root.key) and is_valid_bst(
        root.right, root.key, high
    )


if __name__ == "__main__":
    tree = None
    for k in [50, 30, 70, 20, 40, 60, 80]:
        tree = insert(tree, k)
    assert inorder(tree) == [20, 30, 40, 50, 60, 70, 80]
    found = search(tree, 60)
    assert found is not None and found.key == 60
    assert search(tree, 65) is None
    tree = delete(tree, 20)
    tree = delete(tree, 70)
    tree = delete(tree, 30)
    assert inorder(tree) == [40, 50, 60, 80] and is_valid_bst(tree)
    assert not is_valid_bst(Node(10, Node(5, None, Node(12)), Node(15)))

    skewed = None
    for k in range(1000):
        skewed = insert(skewed, k)
    assert height(skewed) == 999
    print("all tests passed")
