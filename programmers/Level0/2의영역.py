def solution(arr):
    if 2 not in arr:
        return [-1]
    first, last = -1, -1
    for idx, num in enumerate(arr):
        if num == 2:
            if first == -1:
                first = idx
            last = idx
    return arr[first:last+1]


print(solution([1, 2, 1, 4, 5, 2, 9]))
print(solution([1, 2, 1]))
print(solution([1, 1, 1]))
print(solution([1, 2, 1, 2, 1, 10, 2, 1]))