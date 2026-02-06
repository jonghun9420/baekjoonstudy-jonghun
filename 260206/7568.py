import sys

input = sys.stdin.readline

n = int(input().strip())
weight, height = [0] * n,[0] * n
for i in range(n):
    weight[i],height[i] = map(int,input().strip().split(" "))
rank = [1] * n


for i in range(n):
    for j in range(n):
        if weight[i] < weight[j] and height[i] < height[j]:
            rank[i] += 1

for i in rank:
    print(i,end=" ")