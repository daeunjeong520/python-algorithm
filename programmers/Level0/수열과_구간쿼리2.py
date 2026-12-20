def solution(arr, queries):
    answer = []
    for s, e, k in queries:
        min_val = float('inf')
        for i in range(s, e+1):
            if arr[i] > k and arr[i] < min_val:
                min_val = arr[i]
        answer.append(min_val if min_val != float('inf') else -1)
    return answer

print(solution([0, 1, 2, 4, 3], [[0, 4, 2],[0, 3, 2],[0, 2, 2]]))