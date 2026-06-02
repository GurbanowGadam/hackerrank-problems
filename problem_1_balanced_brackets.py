"""
https://www.hackerrank.com/challenges/balanced-brackets/problem

INPUT:
3
{[()]}
{[(])}
{{[[(())]]}}

OUTPUT:
YES
NO
YES
"""

def is_balanced(s):
    stack = []
    brackets = {'(': ')', '{': '}', '[': ']'}
    
    for char in s:
        if char in brackets:
            stack.append(char)
        elif not stack or char != brackets[stack.pop()]:
            return "NO"
    
    return "YES" if not stack else "NO"

if __name__ == "__main__":
    t = int(input().strip())
    input_strings = []
    for _ in range(t):
        input_strings.append(input().strip())

    for s in input_strings:
        result = is_balanced(s)
        print(result)

