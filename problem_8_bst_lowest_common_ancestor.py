"""
https://www.hackerrank.com/challenges/binary-search-tree-lowest-common-ancestor/problem

INPUT:
7
4 2 3 1 7 6 9
2 8

OUTPUT:
2
"""

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, data):
    if root is None:
        return Node(data)

    if data <= root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)

    return root


def lca(root, v1, v2):
    if v1 < root.data and v2 < root.data:
        return lca(root.left, v1, v2)

    if v1 > root.data and v2 > root.data:
        return lca(root.right, v1, v2)

    return root


if __name__ == "__main__":
    n = int(input())
    values = list(map(int, input().split()))
    v1, v2 = map(int, input().split())

    root = None

    for value in values:
        root = insert(root, value)

    ancestor = lca(root, v1, v2)

    print(ancestor.data)