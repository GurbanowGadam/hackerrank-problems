""" 
https://www.hackerrank.com/challenges/simple-text-editor/problem

INPUT:
8
1 abc
3 3
2 3
1 xy
3 2
4 
4 
3 1


OUTPUT:
c
y
a
"""
def processOperations(operations):
    text = ""
    history = []

    for op in operations:
        parts = op.split()
        command = parts[0]

        # APPEND
        if command == "1":
            history.append(text)
            text += parts[1]

        # DELETE
        elif command == "2":
            history.append(text)
            k = int(parts[1])
            text = text[:-k]

        # PRINT
        elif command == "3":
            k = int(parts[1])
            print(text[k - 1])

        # UNDO
        elif command == "4":
            text = history.pop()

if __name__ == "__main__":
    n = int(input().strip())
    operations = [input().strip() for _ in range(n)]
    processOperations(operations)
