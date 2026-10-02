RED = "R"
BLACK = "B"


class RBNode:
    def __init__(self, key, color: str, nil: "RBNode | None" = None):
        self.key = key
        self.color = color
        self.left: RBNode | None = nil
        self.right: RBNode | None = nil
        self.parent: RBNode | None = nil


class RedBlackTree:
    def __init__(self):
        self.nil = RBNode(None, BLACK)
        self.nil.left = self.nil
        self.nil.right = self.nil
        self.nil.parent = self.nil
        self.root = self.nil

    def _transplant(self, target: RBNode, replacement: RBNode) -> None:
        replacement.parent = target.parent
        if target.parent is self.nil:
            self.root = replacement
        elif target is target.parent.left:
            target.parent.left = replacement
        else:
            target.parent.right = replacement

    def _rotate_left(self, node: RBNode) -> None:
        pivot = node.right
        node.right = pivot.left
        if pivot.left is not self.nil:
            pivot.left.parent = node
        self._transplant(node, pivot)
        pivot.left = node
        node.parent = pivot

    def _rotate_right(self, node: RBNode) -> None:
        pivot = node.left
        node.left = pivot.right
        if pivot.right is not self.nil:
            pivot.right.parent = node
        self._transplant(node, pivot)
        pivot.right = node
        node.parent = pivot

    def search(self, key) -> RBNode | None:
        curr = self.root
        while curr is not self.nil:
            if key == curr.key:
                return curr
            curr = curr.left if key < curr.key else curr.right
        return None

    def insert(self, key) -> None:
        parent = self.nil
        curr = self.root
        while curr is not self.nil:
            parent = curr
            if key == curr.key:
                return
            curr = curr.left if key < curr.key else curr.right

        new_node = RBNode(key, RED, self.nil)
        new_node.parent = parent
        if parent is self.nil:
            self.root = new_node
        elif key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
        self._fix_insert(new_node)

    def _fix_insert(self, node: RBNode) -> None:
        while node.parent.color == RED:
            parent = node.parent
            grand = parent.parent
            is_left = parent is grand.left
            uncle = grand.right if is_left else grand.left

            if uncle.color == RED:
                parent.color = BLACK
                uncle.color = BLACK
                grand.color = RED
                node = grand
                continue

            inner_child = parent.right if is_left else parent.left
            if node is inner_child:
                node = parent
                if is_left:
                    self._rotate_left(node)
                else:
                    self._rotate_right(node)
                parent = node.parent

            parent.color = BLACK
            grand.color = RED
            if is_left:
                self._rotate_right(grand)
            else:
                self._rotate_left(grand)
        self.root.color = BLACK

    def shape(self, node: RBNode | None = None) -> str:
        curr = self.root if node is None else node
        if curr is self.nil:
            return "-"
        label = f"{curr.key}{curr.color}"
        if curr.left is self.nil and curr.right is self.nil:
            return label
        if curr.right is self.nil:
            return f"{label}({self.shape(curr.left)})"
        return f"{label}({self.shape(curr.left)}, {self.shape(curr.right)})"

    def black_height(self, node: RBNode | None = None) -> int:
        curr = self.root if node is None else node
        if curr is self.nil:
            return 1
        if curr.color == RED and (curr.left.color == RED or curr.right.color == RED):
            raise ValueError("red violation")
        left_bh = self.black_height(curr.left)
        right_bh = self.black_height(curr.right)
        if left_bh != right_bh:
            raise ValueError("black-height mismatch")
        return left_bh + (1 if curr.color == BLACK else 0)

    def height(self, node: RBNode | None = None) -> int:
        curr = self.root if node is None else node
        if curr is self.nil:
            return -1
        return 1 + max(self.height(curr.left), self.height(curr.right))


if __name__ == "__main__":
    tree = RedBlackTree()
    for k in [41, 38, 31, 12, 19, 8]:
        tree.insert(k)
    assert tree.shape() == "38B(19R(12B(8R), 31B), 41B)"

    large = RedBlackTree()
    for k in range(8000):
        large.insert(k)
    assert large.root.color == BLACK
    assert large.black_height() > 0
    assert large.height() == 22
    found = large.search(4321)
    assert found is not None and found.key == 4321
    assert large.search(9999) is None
    print("all tests passed")
