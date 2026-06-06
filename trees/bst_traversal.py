class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def insert(root, val):
    if root is None:
        return Node(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root


def inorder(root, out):
    if not root:
        return
    inorder(root.left, out)
    out.append(root.val)
    inorder(root.right, out)


if __name__ == "__main__":
    root = None
    for v in [8, 3, 10, 1, 6, 14]:
        root = insert(root, v)
    res = []
    inorder(root, res)
    print(res)
