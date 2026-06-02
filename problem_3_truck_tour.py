""" 
https://www.hackerrank.com/challenges/truck-tour/problem

INPUT:
3
1 5
10 3
3 4

OUTPUT:
1
"""

def truckTour(petrolpumps):
    start = 0
    tank = 0

    for i in range(len(petrolpumps)):
        petrol = petrolpumps[i][0]
        distance = petrolpumps[i][1]

        tank += petrol - distance

        if tank < 0:
            start = i + 1
            tank = 0

    return start    

if __name__ == "__main__":
    n = int(input().strip())
    petrolpumps = []
    for _ in range(n):
        petrolpump = list(map(int, input().rstrip().split()))
        petrolpumps.append(petrolpump)
    result = truckTour(petrolpumps)
    print(result)