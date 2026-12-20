def solution(arr):
    for i in range(0, 11):
        n = 2**i
        if len(arr) <= n:
            arr += [0] * (n-len(arr))
            break
    return arr

print(solution([1, 2, 3, 4, 5, 6]))
print(solution([58, 172, 746, 89]))