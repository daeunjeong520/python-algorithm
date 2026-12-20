def solution(s):
    total, top = 0, 0
    for ch in s.split():
        if ch == "Z":
            total -= top
        else:
            total += int(ch)
            top = int(ch)
    return total
        

print(solution("1 2 Z 3"))
print(solution("10 20 30 40"))
print(solution("10 Z 20 Z 1"))
print(solution("10 Z 20 Z"))
print(solution("-1 -2 -3 Z"))