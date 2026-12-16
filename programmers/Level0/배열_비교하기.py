def solution(arr1, arr2):
    if len(arr1) != len(arr2):
        return 1 if len(arr1) > len(arr2) else -1
    elif sum(arr1) != sum(arr2):
        return 1 if sum(arr1) > sum(arr2) else -1
    else:
        return 0

# 튜플 비교: 첫번째 기준으로 비교하고, 같으면 두번째 기준으로 비교
def solution2(arr1, arr2):
    a = (len(arr1), sum(arr1))
    b = (len(arr2), sum(arr2))
    if a > b:
        return 1
    elif a < b:
        return -1
    else:
        return 0

print(solution2([49, 13], [70, 11, 2]))
print(solution2([100, 17, 84, 1], [55, 12, 65, 36]))
print(solution2([1, 2, 3, 4, 5], [3, 3, 3, 3, 3]))