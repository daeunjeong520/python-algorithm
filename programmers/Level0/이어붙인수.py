def solution(num_list):
    odd, even = "", ""
    for n in num_list:
        if n % 2:
            odd += str(n)
        else:
            even += str(n)
    return int(odd) + int(even)

print(solution([3,4,5,2,1]))