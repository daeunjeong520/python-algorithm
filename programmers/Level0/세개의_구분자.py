def solution(myStr):
    myStr = myStr.replace("a", " ").replace("b", " ").replace("c", " ")
    myStr = myStr.split()
    return myStr if myStr else ["EMPTY"]

print(solution("baconlettucetomato"))
print(solution("abcd"))
print(solution("cabab"))