import sys

input = sys.stdin.readline

n,m = map(int, input().strip().split(" "))

sky = []

future = [[-1] * m for _ in range(n)]

flag = 0
count = 0

for i in range(n):
    sky.append(list(input().strip()))
    for j in range(m):
        if flag == 1:
            future[i][j] = count
            count+=1
        if sky[i][j] == 'c':
            future[i][j] = 0
            flag = 1
            count = 1
    flag = 0
        
for i in range(n):
    for j in range(m):
        print(future[i][j],end=" ")
    print("")