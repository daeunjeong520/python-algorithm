def solution(s):
    stack = []
    for ch in s:
        if ch == "(":
            stack.append(ch)
        else:
            if not stack:     # ) 인데 꺼낼게 없음
                return False
            stack.pop()       # ( 꺼냄
    return not stack          # 스택이 비어있어야 함


# () 괄호가 한종류라 count만 하는 방법(공간 O(1)으로 줄임)
def solution2(s):
    cnt = 0
    for ch in s:
        if ch == "(":
            cnt += 1
        else:
            if cnt == 0:
                return False
            cnt -= 1
    return cnt == 0


print(solution("()()"))
print(solution("(())()"))
print(solution(")()("))
print(solution("(()("))