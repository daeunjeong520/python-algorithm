def solution(s):
    stack = []
    for ch in s:
        if not stack or stack[-1] != ch:
            stack.append(ch)
        else:
            stack.pop()
    return int(not stack)


print(solution("baabaa"))
print(solution("cdcd"))
print(solution("cbaabc"))