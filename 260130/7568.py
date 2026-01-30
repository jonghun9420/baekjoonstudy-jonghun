# 덩치 등수
import sys
input = sys.stdin.readline
number = int(input().strip())
listman = [[0]*2 for _ in range(number)]
for i in range(number):
    line = input().strip()
    listman[i][0],listman[i][1] = map(int,line.split(" "))


rank = [1 for _ in range(number)]
counter=0

for man in listman:
    for i in range(number):
        if man[0] < listman[i][0] and man[1] < listman[i][1]:
            rank[counter]+=1
    counter+=1

for i in rank:
    print(i, end=" ")