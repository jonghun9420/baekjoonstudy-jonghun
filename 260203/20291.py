import sys

input = sys.stdin.readline

file_num = input().strip()

dic = {}

for i in range(int(file_num)):
    line = input().strip()
    ext = line.split(".")[1]
    if ext not in dic:
        dic[ext] = 1
    else:
        dic[ext]+=1

keys = sorted(list(dic.keys()))

for i in keys:
    print(f"{i} {dic[i]}")
