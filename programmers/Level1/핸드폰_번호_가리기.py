def solution(phone_number):
    last = phone_number[-4:]
    return "*"*(len(phone_number)-4) + last

print(solution("01033331234"))
print(solution("027778888"))