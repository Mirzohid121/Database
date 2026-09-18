class Node:
    def __init__(self, val, next_node: "Node | None" = None):
        self.val = val
        self.next = next_node


def has_cycle(head: Node | None) -> bool:
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def build_linked_list(values: list, loop_to: int | None = None) -> Node | None:
    if not values:
        return None
    nodes = [Node(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if loop_to is not None:
        nodes[-1].next = nodes[loop_to]
    return nodes[0]


if __name__ == "__main__":
    assert has_cycle(build_linked_list([1, 2, 3, 4, 5], loop_to=1))
    assert has_cycle(build_linked_list([1], loop_to=0))
    assert not has_cycle(build_linked_list([1, 2, 3, 4, 5]))
    assert not has_cycle(build_linked_list([1]))
    assert not has_cycle(None)
    print("all tests passed")
