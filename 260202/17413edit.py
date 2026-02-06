# while stack : 스택이 비워질 때까지 true 반환

txt = input()

answer = []
stack = []
in_tag = 0

for ch in txt:
    if ch == '<':
        while stack:
            answer.append(stack.pop())
        in_tag = True
        answer.append(ch)
    elif ch == '>':
        in_tag = False
        answer.append(ch)
    elif in_tag:
        answer.append(ch)
    else:
        if ch == ' ':
            while stack:
                answer.append(stack.pop())
            answer.append(ch)
        else:
            stack.append(ch)

while stack:
    answer.append(stack.pop())

print(''.join(answer))