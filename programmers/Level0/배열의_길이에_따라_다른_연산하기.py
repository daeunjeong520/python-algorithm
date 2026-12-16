def solution(arr, n):
    start = 0 if len(arr) % 2 else 1
    for i in range(start, len(arr), 2):
        arr[i] += n
    return arr

print(solution([49, 12, 100, 276, 33], 27))
print(solution([444, 555, 666, 777], 100))