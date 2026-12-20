from collections import Counter

def solution(s):
    answer = []
    cnt = Counter(s)
    for k in cnt:
        if cnt[k] == 1:
            answer.append(k)
    return "".join(sorted(answer))

def solution2(s):
    answer = []
    for ch in s:
        if s.count(ch) == 1:
            answer.append(ch)
    return "".join(sorted(answer))

print(solution2("abcabcadc"))
print(solution2("abdc"))
print(solution2("hello"))