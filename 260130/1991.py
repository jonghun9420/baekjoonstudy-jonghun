# tree
import sys

input = sys.stdin.readline
number = int(input().strip())
tree = [[0] * 3 for _ in range(number)]
counter = 0
for i in range(number):
    tree[i][0],tree[i][1],tree[i][2] = input().strip().split(" ")
    for j in range(3):
        if tree[i][j] != ".":
            counter+=1

print(counter)

def preorder(tree):
    print(tree[i][0])
    if(tree[i][1]!="."):
        print(tree[i][1])
        i+=1
    else:
        if(tree[i][2]!="."):
            print(tree[i][2])
            i+=1

