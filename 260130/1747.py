import math
import sys

def is_prime(num):
    if num<2:
        return False
    for i in range(2,int(math.sqrt(num))+1):
        if num%i==0:
            return False
    return True

def is_pelindrome(num):
    num = str(num)
    left,right = 0, len(num)-1
    while left < right:
        if num[left]==num[right]:
            left+=1
            right-=1
        else:
            return False
    return True

input = sys.stdin.readline
num = int(input().strip())

for i in range(num,2000000+1):
    if is_pelindrome(i) and is_prime(i):
        print(i)
        break
