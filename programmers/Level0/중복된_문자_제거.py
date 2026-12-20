def solution(my_string):
    answer = []
    for ch in my_string:
        if ch not in answer:
            answer.append(ch)
    return "".join(answer)

# dict.fromkeys(): 여러키를 한꺼번에 넣어서 딕셔너리 만드는 함수(순서 유지함)
def solution2(my_string):
    d = dict.fromkeys(my_string)
    return "".join(d)

print(solution2("people"))
print(solution2("We are the world"))