def solution(n):
    remains = []
    answer = 0
    while n > 0:
        remains.append(n%3)
        n //= 3

    for i in remains:
        answer = answer * 3 + i
    return answer

print(solution(45))
print(solution(125))