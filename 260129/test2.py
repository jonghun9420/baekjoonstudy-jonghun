counts = {}
data = ["ash","ash","ash","maple","maple","palm"]

counts = {}
for item in data:
    if item in counts:
        counts[item]+=1
    else:
        counts[item]=1

print(counts)