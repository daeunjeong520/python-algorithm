def solution(food):
    answer = []
    for idx, f in enumerate(food[1:], 1):
        answer.append(str(idx) * (f//2))
    return "".join(answer + ["0"] + answer[::-1])

print(solution([1,3,4,6]))
print(solution([1,7,1,2]))
