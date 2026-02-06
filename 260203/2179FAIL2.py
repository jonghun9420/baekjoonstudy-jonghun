import sys

input = sys.stdin.readline

num = int(input().strip())

otxt = []

for _ in range(num):
    otxt.append(input().strip())

txt = sorted(otxt)

dic = {}

for i in range(len(txt)-1):
    k=0
    while k < len(txt[i]) and k < len(txt[i+1]):
        if txt[i][k] == txt[i+1][k]:
            if i not in dic:
                dic[i] = 1
                k+=1
            else:
                dic[i] +=1
                k+=1
        else:
            break

max_val = max(dic.values())
max_key = []

for k,v in dic.items():
    if v == max_val:
        max_key.append(k)

real_max_key = 0

for i in otxt:
    for j in max_key:
        if i == txt[j]:
            real_max_key = txt[j]
            break

print(real_max_key)
print(txt[txt.index(real_max_key)+1])

# FAIL # wrong answer