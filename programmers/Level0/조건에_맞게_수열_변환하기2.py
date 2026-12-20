def solution(arr):
    cnt = 0
    temp = []
    while True:
        for num in arr:
            if num >= 50 and num % 2 == 0:
                num //= 2
            elif num < 50 and num % 2:
                num = num * 2 + 1
            temp.append(num)

        if temp == arr:
            return cnt
        arr = temp
        temp = []
        cnt += 1

print(solution([1, 2, 3, 100, 99, 98]))