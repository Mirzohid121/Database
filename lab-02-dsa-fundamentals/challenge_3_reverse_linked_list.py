class Node:
    def __init__(self, val, next_node: "Node | None" = None):
        self.val = val
        self.next = next_node


def reverse_list(head: Node | None) -> Node | None:
    prev = None
    curr = head
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def from_list(values: list) -> Node | None:
    head = None
    for val in reversed(values):
        head = Node(val, head)
    return head


def to_list(head: Node | None) -> list:
    result = []
    curr = head
    while curr is not None:
        result.append(curr.val)
        curr = curr.next
    return result


if __name__ == "__main__":
    assert to_list(reverse_list(from_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse_list(from_list([7]))) == [7]
    assert reverse_list(None) is None
    print("all tests passed")
