line = input()

cntA = 0

for i in line:
    if i == 'a':
        cntA += 1

line = line+line

cntB = []

for j in range(int(len(line)/2)):
    cntBB = 0
    for k in line[j:cntA+j]:
        if k == 'b':
            cntBB+=1
    cntB.append(cntBB)

min = 100000000      
for l in cntB:
    if l < min:
        min = l

print(min)
