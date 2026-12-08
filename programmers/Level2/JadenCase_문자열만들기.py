def solution(s):
    answer = []
    idx = 0
    for ch in s.lower():
        if ch == " ":
            answer.append(" ")
            idx = 0
        else:
            answer.append(ch.upper() if idx == 0 else ch)
            idx += 1
    return "".join(answer)

# 연속된 공백: s.split(" ") -> " ".join()
def solution2(s):
    return " ".join(word.capitalize() for word in s.split(" "))


print(solution("3people unFollowed   me"))
print(solution("for the last week"))
print(solution2("3people unFollowed   me"))
print(solution2("for the last week"))