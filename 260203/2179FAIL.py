import sys

input = sys.stdin.readline

num = int(input().strip())
txt = []
for i in range(num):
    txt.append(list(input().strip()))

relation = [[0]*num for _ in range(num)]

for i in range(num):
    for j in range(i+1,num,1):
        k = 0
        while k < len(txt[i]) and k < len(txt[j]):
            if txt[i][k] == txt[j][k]:
                relation[i][j] += 1
                k+=1
            else:
                break

max = 0

for i in range(num):
    for j in range(i+1,num,1):
        if relation[i][j] > max:
            max = relation[i][j]

for i in range(num):
    for j in range(i+1,num,1):
        if relation[i][j] == max:
            for k in txt[i]:
                print(k,end="")
            print("")
            for l in txt[j]:
                print(l,end="")
            break