import sys

input = sys.stdin.readline

n = int(input().strip())
txt = [input().strip() for _ in range(n)]
check = [2] * 10
count = 0


for i in txt:
    k = int(i.split(" ")[0])-1
    v = int(i.split(" ")[1])
    if check[k] != 2:
        if check[k] != v:
            count += 1
            check[k] = v
    else:
        check[k] = v

print(count)