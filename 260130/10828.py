import sys

input = sys.stdin.readline
number = int(input().strip())
stack = []
for _ in range(number):
    line = input().strip()
    try:
        a, b = line.split(" ")
    except Exception:
        a, b = line, 0
    match a:
        case "push":
            stack.append(b)
        case "pop":
            if len(stack) != 0:
                temp = stack[-1]
                stack.pop()
                print(temp)
            else:
                print(-1)
        case "size":
            print(len(stack))
        case "empty":
            if len(stack) == 0:
                print(1)
            else:
                print(0)
        case "top":
            if len(stack) != 0:
                print(stack[-1])
            else:
                print(-1)

print(stack)