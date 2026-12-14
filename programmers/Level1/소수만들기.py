from itertools import combinations

def solution(nums):
    answer = 0
    is_prime = [True] * 3001
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(3001**0.5)+1):
        if is_prime[i]:
            for j in range(i*i, 3001, i):
                is_prime[j] = False

    for a, b, c in combinations(nums, 3):
        if is_prime[a+b+c]:
            answer += 1
    return answer

print(solution([1,2,3,4]))
print(solution([1,2,7,6,4]))