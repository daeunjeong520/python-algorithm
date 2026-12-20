def solution(age):
    answer = []
    for ch in str(age):
        answer.append(chr(int(ch) + ord("a")))
    return "".join(answer)

print(solution(23))
print(solution(51))
print(solution(100))