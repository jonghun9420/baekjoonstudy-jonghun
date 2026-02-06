import sys

input = sys.stdin.readline

n,m = map(int,input().strip().split(" "))

bulb = input().strip().split(" ")
bulb.insert(0,1)

for i in range(m):
    command = list(map(int,input().strip().split(" ")))
    match command[0]:
        case 1:
            bulb[command[1]] = command[2]
        case 2:
            for i in range(command[1],command[2]+1,1):
                bulb[i] = int(not bulb[i])
        case 3:
            bulb[command[1]:command[2]] = 0
        case 4:
            bulb[command[1]:command[2]] = 1

for i in bulb[1:]:
    print(i,end=" ")

