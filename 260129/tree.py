import sys

treelist = []

input = sys.stdin.readline

while True:
    line = input().strip()
    if line == "":
        break
    treelist.append(line)

treelist.sort()
counter = {}
sortedlist = sorted(list(set(treelist)))
lentree = len(treelist)
    
for item in treelist:
    if item in counter:
        counter[item]+=1
    else:
        counter[item]=1



for i in sortedlist:
    print(f"{i} {counter[i]/lentree*100:.4f}")