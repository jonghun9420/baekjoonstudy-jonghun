# 10 to binary
# def to_n(num, n):
#     rlist = []
#     while True:
#         remainder = num%n
#         quotient = num//n
#         num = quotient
#         rlist.append(remainder)
#         if quotient == 0:
#             break
#     return rlist[::-1]
import sys

input = sys.stdin.readline
A, B = input().strip().split(" ")

f1,f2 = False, False
alist, blist = [], []
for i in reversed(range(2,37)):
    try:
        alist.append(int(A,i))
    except Exception:
        f1 = True
    try:
        blist.append(int(B,i))
    except Exception:
        f2 = True
    if f1 and f2:
        break

txt = []


for i in range(len(alist)):
    for j in range(len(blist)):
        if(alist[i]==blist[j] and i!=j):
            txt.append(f"{alist[i]} {36-i} {36-j}")

match len(txt):
    case 0:
        print("Impossible")
    case 1:
        print(txt[0])
    case _:
        print("Multiple")

