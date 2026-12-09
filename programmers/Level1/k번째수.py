def solution(arr, commands):
    answer = []
    for i, j, k in commands:
        num = sorted(arr[i-1:j])[k-1]
        answer.append(num)
    return answer

print(solution([1, 5, 2, 6, 3, 7, 4], [[2, 5, 3], [4, 4, 1],[1, 7, 3]]))
