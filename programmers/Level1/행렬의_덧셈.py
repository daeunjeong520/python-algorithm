def solution(arr1, arr2):
    for i in range(len(arr1)):
        for j in range(len(arr1[0])):
            arr1[i][j] += arr2[i][j]
    return arr1

def solution2(arr1, arr2):
    return [[i + j for i, j in zip(r1, r2)] for r1, r2 in zip(arr1, arr2)]

print(solution2([[1,2],[2,3]], [[3,4],[5,6]]))
print(solution2([[1],[2]], [[3],[4]]))