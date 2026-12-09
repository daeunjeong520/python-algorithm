from itertools import combinations 

def solution(numbers):
    answer = set()
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            answer.add(numbers[i]+numbers[j])
    return sorted(answer)

def solution2(numbers):
    return sorted(set(a + b for a, b in list(combinations(numbers, 2))))


print(solution([2,1,3,4,1]))
print(solution([5,0,2,7]))
print(solution2([2,1,3,4,1]))
print(solution2([5,0,2,7]))