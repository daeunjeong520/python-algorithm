def count_divisor(num):
    cnt = 0
    for i in range(1, int(num**0.5)+1):
        if num % i == 0:
            cnt += 2
            if i * i == num:
                cnt -= 1
    return cnt

def solution(number, limit, power):
    total = 0
    for num in range(1, number+1):
        cnt_divisor = count_divisor(num)
        total += power if cnt_divisor > limit else cnt_divisor
    return total

# 각 약수가 자기 배수들에게 1씩 더해줌
# 1 -> 1 2 3 4 5.. 의 약수 -> 전부 +1
# 2 -> 2 4 6 .. 의 약수 -> 전부 +1
# 3 -> 3 6 .. 의 약수 -> 전부 +1
# cnt[x]가 x의 약수 개수가 됨
def solution2(number, limit, power):
    cnt = [0] * (number + 1)
    for i in range(1, number+1):
        for j in range(i, number+1, i):
            cnt[j] += 1

    total = 0
    for num in range(1, number+1):
        total += cnt[num] if cnt[num] <= limit else power
    return total

print(solution2(5, 3, 2))
print(solution2(10, 3, 2))