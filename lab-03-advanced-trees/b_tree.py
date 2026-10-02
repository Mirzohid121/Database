from bisect import bisect_left


class BTreeNode:
    def __init__(self, leaf: bool = True):
        self.leaf = leaf
        self.keys: list = []
        self.children: list[BTreeNode] = []


class BTree:
    def __init__(self, t: int = 2):
        if t < 2:
            raise ValueError("minimum degree t must be at least 2")
        self.t = t
        self.root = BTreeNode(leaf=True)

    def search(self, key, node: BTreeNode | None = None):
        curr = self.root if node is None else node
        idx = bisect_left(curr.keys, key)
        if idx < len(curr.keys) and curr.keys[idx] == key:
            return curr, idx
        if curr.leaf:
            return None
        return self.search(key, curr.children[idx])

    def insert(self, key) -> None:
        if self.search(key) is not None:
            return
        root = self.root
        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(leaf=False)
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self.root = new_root
        self._insert_nonfull(self.root, key)

    def _split_child(self, parent: BTreeNode, child_idx: int) -> None:
        t = self.t
        full_child = parent.children[child_idx]
        right_sibling = BTreeNode(leaf=full_child.leaf)
        median_key = full_child.keys[t - 1]
        right_sibling.keys = full_child.keys[t:]
        full_child.keys = full_child.keys[: t - 1]
        if not full_child.leaf:
            right_sibling.children = full_child.children[t:]
            full_child.children = full_child.children[:t]
        parent.keys.insert(child_idx, median_key)
        parent.children.insert(child_idx + 1, right_sibling)

    def _insert_nonfull(self, node: BTreeNode, key) -> None:
        while not node.leaf:
            idx = bisect_left(node.keys, key)
            if len(node.children[idx].keys) == 2 * self.t - 1:
                self._split_child(node, idx)
                if key > node.keys[idx]:
                    idx += 1
            node = node.children[idx]
        node.keys.insert(bisect_left(node.keys, key), key)

    def delete(self, key) -> None:
        self._delete_from(self.root, key)
        if not self.root.keys and not self.root.leaf:
            self.root = self.root.children[0]

    def _delete_from(self, node: BTreeNode, key) -> None:
        t = self.t
        idx = bisect_left(node.keys, key)
        if idx < len(node.keys) and node.keys[idx] == key:
            if node.leaf:
                node.keys.pop(idx)
                return
            left_child = node.children[idx]
            right_child = node.children[idx + 1]
            if len(left_child.keys) >= t:
                pred = self._extreme_key(left_child, take_max=True)
                node.keys[idx] = pred
                self._delete_from(left_child, pred)
            elif len(right_child.keys) >= t:
                succ = self._extreme_key(right_child, take_max=False)
                node.keys[idx] = succ
                self._delete_from(right_child, succ)
            else:
                self._merge(node, idx)
                self._delete_from(left_child, key)
            return

        if node.leaf:
            return
        if len(node.children[idx].keys) == t - 1:
            idx = self._ensure_min_keys(node, idx)
        self._delete_from(node.children[idx], key)

    def _ensure_min_keys(self, parent: BTreeNode, idx: int) -> int:
        t = self.t
        child = parent.children[idx]
        if idx > 0 and len(parent.children[idx - 1].keys) >= t:
            left = parent.children[idx - 1]
            child.keys.insert(0, parent.keys[idx - 1])
            parent.keys[idx - 1] = left.keys.pop()
            if not left.leaf:
                child.children.insert(0, left.children.pop())
            return idx
        if idx < len(parent.keys) and len(parent.children[idx + 1].keys) >= t:
            right = parent.children[idx + 1]
            child.keys.append(parent.keys[idx])
            parent.keys[idx] = right.keys.pop(0)
            if not right.leaf:
                child.children.append(right.children.pop(0))
            return idx
        merge_idx = idx if idx < len(parent.keys) else idx - 1
        self._merge(parent, merge_idx)
        return merge_idx

    def _merge(self, parent: BTreeNode, idx: int) -> None:
        left = parent.children[idx]
        right = parent.children.pop(idx + 1)
        left.keys.append(parent.keys.pop(idx))
        left.keys.extend(right.keys)
        left.children.extend(right.children)

    @staticmethod
    def _extreme_key(node: BTreeNode, take_max: bool):
        while not node.leaf:
            node = node.children[-1 if take_max else 0]
        return node.keys[-1 if take_max else 0]

    def shape(self, node: BTreeNode | None = None) -> str:
        curr = self.root if node is None else node
        text = "[" + " ".join(map(str, curr.keys)) + "]"
        if curr.leaf:
            return text
        return text + "(" + ", ".join(self.shape(c) for c in curr.children) + ")"

    def keys(self, node: BTreeNode | None = None) -> list:
        curr = self.root if node is None else node
        if curr.leaf:
            return list(curr.keys)
        result = []
        for idx, child in enumerate(curr.children):
            result.extend(self.keys(child))
            if idx < len(curr.keys):
                result.append(curr.keys[idx])
        return result

    def check(self) -> None:
        leaf_depths = set()

        def validate(node: BTreeNode, depth: int, is_root: bool) -> None:
            if not is_root:
                assert self.t - 1 <= len(node.keys) <= 2 * self.t - 1
            if node.leaf:
                leaf_depths.add(depth)
            else:
                assert len(node.children) == len(node.keys) + 1
                for child in node.children:
                    validate(child, depth + 1, False)

        validate(self.root, 0, True)
        assert len(leaf_depths) <= 1
        all_keys = self.keys()
        assert all_keys == sorted(all_keys)


if __name__ == "__main__":
    import random

    bt = BTree(t=2)
    for k in range(1, 8):
        bt.insert(k)
    assert bt.shape() == "[2 4]([1], [3], [5 6 7])"

    rng = random.Random(1)
    for degree in (2, 3, 16):
        tree = BTree(t=degree)
        ref = set()
        for k in rng.sample(range(5000), 2000):
            tree.insert(k)
            ref.add(k)
        tree.check()
        for k in rng.sample(sorted(ref), 1500):
            tree.delete(k)
            ref.discard(k)
        tree.check()
        assert tree.keys() == sorted(ref)
        assert all(tree.search(k) is not None for k in ref)
        assert tree.search(-1) is None
    print("all tests passed")
