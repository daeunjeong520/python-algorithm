def solution(arr, divisor):
    nums = [n for n in arr if n % divisor == 0]
    return sorted(nums) if nums else [-1]

print(solution([5,9,7,10], 5))
print(solution([2,36,1,3], 1))
print(solution([3,2,6], 10))