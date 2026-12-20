def solution(array, n):
    min_abs = float('inf')
    min_val = 0
    for num in array:
        if abs(n-num) < min_abs or (abs(n-num) == min_abs and num < min_val):
            min_abs = abs(n-num)
            min_val = num
    return min_val

# (거리, 값) -> 먼저 거리로 비교, 거리가 같으면 값으로 비교
def solution2(array, n):
    return min(array, key=lambda x: (abs(n-x), x))

print(solution2([3, 10, 28], 20))
print(solution2([10, 11, 12], 13))
print(solution2([1, 4, 2, 5], 3))