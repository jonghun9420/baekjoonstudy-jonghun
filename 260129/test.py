treelist = []

while True:
    i = input()
    if not i:
        break
    treelist.append(i)

treelist.sort()
ratios = {}
sortedlist = sorted(list(set(treelist)))
    
for item in sortedlist:
    counter = 0
    for i in treelist:
        if i == item:
            counter += 1
    ratio = counter/len(treelist)*100
    ratios[item] = f"{ratio:.4f}%"

for i in sortedlist:
    print(f"{i} {ratios[i]}")