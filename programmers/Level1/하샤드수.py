def solution(x):
    total = sum(int(i) for i in str(x))
    return True if x % total == 0 else False

print(solution(10))
print(solution(12))
print(solution(11))
print(solution(13))