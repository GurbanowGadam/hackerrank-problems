"""
https://www.hackerrank.com/challenges/30-binary-search-trees/problem

INPUT:
7
3 5 2 1 4 6 7

OUTPUT:
3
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


def getHeight(root):
    if root is None:
        return -1

    left_height = getHeight(root.left)
    right_height = getHeight(root.right)

    return max(left_height, right_height) + 1


if __name__ == "__main__":
    n = int(input())
    values = list(map(int, input().split()))

    root = None

    for value in values:
        root = insert(root, value)

    print(getHeight(root))