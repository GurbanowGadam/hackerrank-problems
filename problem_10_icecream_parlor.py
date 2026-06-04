"""
https://www.hackerrank.com/challenges/icecream-parlor/problem

INPUT:
2
4
5
1 4 5 3 2
4
4
2 2 4 3

OUTPUT:
1 4
1 2
"""

def icecreamParlor(m, arr):
    seen = {}

    for i in range(len(arr)):
        current = arr[i]
        needed = m - current

        if needed in seen:
            return [seen[needed], i + 1]

        seen[current] = i + 1


if __name__ == "__main__":
    t = int(input())

    for _ in range(t):
        money = int(input())
        n = int(input())
        arr = list(map(int, input().split()))
        result = icecreamParlor(money, arr)

        print(result[0], result[1])