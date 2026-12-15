def solution(arr):
    answer = []
    for num in arr:
        answer.extend([num] * num)
    return answer

print(solution([5, 1, 4]))
print(solution([6, 6]))
print(solution([1]))