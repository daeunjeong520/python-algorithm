def solution(my_string, n):
    return "".join(ch*n for ch in my_string)

print(solution("hello", 3))