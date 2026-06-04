"""
https://www.hackerrank.com/challenges/linkedin-practice-dictionaries-and-maps/problem

INPUT:
4
sam 99912222
tom 11122222
harry 12299933
sam
edward
harry

OUTPUT:
sam=99912222
Not found
harry=12299933
"""

import sys

n = int(input())

phone_book = {}

for _ in range(n):
    name, phone = input().split()
    phone_book[name] = phone

for line in sys.stdin:
    query = line.strip()

    if query in phone_book:
        print(query + "=" + phone_book[query])
    else:
        print("Not found")