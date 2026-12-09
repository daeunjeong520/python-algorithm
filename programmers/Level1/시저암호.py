def solution(s, n):
    answer = []
    for ch in s:
        if ch == " ":
            answer.append(ch)
        elif ch.isupper():
            answer.append(chr((ord(ch)-ord("A")+n)%26 + ord("A")))
        else:
            answer.append(chr((ord(ch)-ord("a")+n)%26 + ord("a")))
    return "".join(answer)


print(solution("AB", 1))
print(solution("z", 1))
print(solution("a B z", 4))