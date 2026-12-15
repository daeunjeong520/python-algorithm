import re

def solution(my_string):
    vowel = "aeiou"
    return "".join(ch for ch in my_string if ch not in vowel)

# 정규표현식
def solution2(my_string):
    return re.sub("[aeiou]", "", my_string)

print(solution2("bus"))
print(solution2("nice to meet you"))