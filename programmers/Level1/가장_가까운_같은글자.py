def solution(s):
    answer = []
    d = dict()
    for idx, ch in enumerate(s):
        answer.append(idx-d[ch] if ch in d else -1)
        d[ch] = idx
    return answer


print(solution("banana"))
print(solution("foobar"))