MATCHING_BRACKETS = {")": "(", "]": "[", "}": "{"}
OPENING_BRACKETS = set(MATCHING_BRACKETS.values())


def is_balanced(text: str) -> bool:
    stack: list[str] = []
    for ch in text:
        if ch in OPENING_BRACKETS:
            stack.append(ch)
        elif ch in MATCHING_BRACKETS:
            if not stack or stack.pop() != MATCHING_BRACKETS[ch]:
                return False
    return len(stack) == 0


if __name__ == "__main__":
    assert is_balanced("(a[b]{c})")
    assert is_balanced("")
    assert is_balanced("no brackets")
    assert is_balanced("{[()]}")
    assert not is_balanced("([)]")
    assert not is_balanced("((")
    assert not is_balanced(")")
    assert not is_balanced("{[}")
    print("all tests passed")
