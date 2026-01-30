import sys

# 투 포인터 탐색과 palindrome
def is_palindrome(text):
    left, right = 0, len(text)-1
    while left < right:
        if text[left] == text[right]:
            left+=1
            right-=1
        else:
            return False
    return True

def where_is(text):
    for i in range(len(text)):
        if is_palindrome(text[i:]):
            return i
        
input = sys.stdin.readline
text = input().strip()
print(where_is(text)+len(text))