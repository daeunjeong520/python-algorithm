def solution(a, d, included):
    total = 0
    for i in range(len(included)):
        if included[i]:
            total += a
        a += d
    return total


print(solution(3, 4, [True, False, False, True, True]))
print(solution(7, 1, [False, False, False, True, False, False, False]))