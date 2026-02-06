import sys

input = sys.stdin.readline

txt = input().strip()

reversed_txt = []
index = -1
tagindex1,tagindex2 = 0,0
flag, flag2 = 0, 0
isarrow = 0
isspace = 0
spaceindex = 0


for i in txt:
    index+=1
    if i == "<":
        if flag == 0:
            flag = 1
            isarrow == 1
            tagindex1 = index
            for j in range(index-1,-1,-1):
                reversed_txt.append(txt[j])
        else:
            tagindex1 = index
            isarrow = 1
            for k in range(index-1, tagindex2,-1):
                reversed_txt.append(txt[k])
    if i == ">":
        tagindex2 = index
        isarrow = 0
        reversed_txt.append(txt[tagindex1:index+1])

    if i == " " and isarrow == 0 and isspace == 0:
        flag2 = 1
        if isspace == 0:
            isspace == 1
            spaceindex = index
        else:
            for u in range(index-1 ,spaceindex, -1):
                reversed_txt.append(txt[k])


if flag == 0 and flag2 == 0:
    print(txt[::-1])
else:
    for l in reversed_txt:
        print(l,end="")