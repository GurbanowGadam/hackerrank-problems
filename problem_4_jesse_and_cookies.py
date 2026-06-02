"""
https://www.hackerrank.com/challenges/jesse-and-cookies/problem

INPUT:
6 7
1 2 3 9 10 12 

OUTPUT:
2
"""
import heapq

def cookies(k, A):
    heapq.heapify(A)

    operations = 0
    while len(A) >= 2 and A[0] < k:
        first = heapq.heappop(A)
        second = heapq.heappop(A)
        new_cookie = first + 2*second
        
        heapq.heappush(A, new_cookie)
        operations += 1

    if A[0] >= k:
        return operations
    else:
        return -1
    
if __name__ == '__main__':
    nk = input().split()
    n = int(nk[0])
    k = int(nk[1])

    A = list(map(int, input().rstrip().split()))
    result = cookies(k, A)
    print(result)