def solution(my_string):
    temp = []
    answer = 0
    for ch in my_string:
        if ch.isdigit():
            temp.append(ch)
        elif temp:
            answer += int("".join(temp))
            temp.clear()
    answer += int("".join(temp)) if temp else 0
    return answer

def solution2(my_string):
    s = "".join(ch if ch.isdigit() else " " for ch in my_string)
    return sum(int(i) for i in s.split())

print(solution2("aAb1B2cC34oOp"))
print(solution2("1a2b3c4d123Z"))
print(solution2("abc123"))
print(solution2("abcde"))