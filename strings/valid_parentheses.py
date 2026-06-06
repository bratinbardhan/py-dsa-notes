def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack


if __name__ == "__main__":
    for test in ["()[]{}", "(]", "({[]})"]:
        print(test, "->", is_valid(test))
