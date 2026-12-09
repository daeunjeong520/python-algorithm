def solution(t, p):
    cnt = 0
    for i in range(0, len(t)-len(p)+1):
        num = t[i:i+len(p)]
        if num <= p:
            cnt += 1
    return cnt

print(solution("3141592", "271"))
print(solution("500220839878", "7"))
print(solution("10203", "15"))