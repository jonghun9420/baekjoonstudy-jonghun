import sys
input = sys.stdin.readline

n = int(input())
words = [input().rstrip() for _ in range(n)]

# (원래 인덱스, 단어) 형태로 저장 후 단어 기준 정렬
indexed = sorted(enumerate(words), key=lambda x: x[1])

def common_prefix_len(a: str, b: str) -> int:
    limit = min(len(a), len(b))
    cnt = 0
    for i in range(limit):
        if a[i] == b[i]:
            cnt += 1
        else:
            break
    return cnt

# 각 단어(원래 인덱스 기준)가 참여할 수 있는 최대 접두사 길이를 기록
best_len = [0] * n
max_len = 0

# 정렬된 상태에서 인접한 단어들끼리만 접두사 길이 비교
for i in range(n - 1):
    w1 = indexed[i][1]
    w2 = indexed[i + 1][1]
    l = common_prefix_len(w1, w2)
    if l == 0:
        continue
    max_len = max(max_len, l)
    i1, i2 = indexed[i][0], indexed[i + 1][0]
    if l > best_len[i1]:
        best_len[i1] = l
    if l > best_len[i2]:
        best_len[i2] = l

# max_len에 해당하는 단어들 중, 입력 순서대로 두 개를 고름
first_word = None
prefix = None

for i in range(n):
    if best_len[i] == max_len:
        if first_word is None:
            first_word = words[i]
            prefix = words[i][:max_len]
        else:
            if words[i].startswith(prefix):
                print(first_word)
                print(words[i])
                break
