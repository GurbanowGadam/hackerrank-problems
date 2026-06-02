"""
https://www.hackerrank.com/challenges/find-the-running-median/problem

INPUT:
6
12 4 5 3 8 7

OUTPUT:
12.0
8.0
5.0
4.0
5.0
5.0
"""
import heapq

def runningMedian(a):
    left = []   # max heap
    right = []  # min heap
    result = []

    for num in a:
        if not left or num <= -left[0]:
            heapq.heappush(left, -num)
        else:
            heapq.heappush(right, num)

        if len(left) > len(right) + 1:
            moved = -heapq.heappop(left)
            heapq.heappush(right, moved)
        elif len(right) > len(left) + 1:
            moved = heapq.heappop(right)
            heapq.heappush(left, -moved)

        if len(left) == len(right):
            median = (-left[0] + right[0]) / 2
        elif len(left) > len(right):
            median = -left[0]
        else:
            median = right[0]

        result.append(median)
        print(median)

    return result

if __name__ == '__main__':
    n = int(input().strip())
    a = []
    for _ in range(n):
        a.append(int(input().strip()))

    result = runningMedian(a)
    # print(result)
