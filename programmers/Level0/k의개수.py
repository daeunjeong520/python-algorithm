def solution(i, j, k):
    cnt = 0
    for i in range(i, j+1):
        cnt += str(i).count(str(k))
    return cnt


print(solution(1, 13, 1))
print(solution(10, 50, 5))
print(solution(3, 10, 2))