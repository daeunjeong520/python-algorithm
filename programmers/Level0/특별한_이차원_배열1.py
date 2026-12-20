def solution(n):
    answer = [[0]*n for _ in range(n)]
    for i in range(n):
        answer[i][i] = 1  # [0][0], [1][1], [2][2]..
    return answer


print(solution(3))
print(solution(6))