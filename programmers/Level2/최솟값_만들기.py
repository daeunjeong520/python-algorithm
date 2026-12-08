def solution(A,B):
    A, B = sorted(A), sorted(B, reverse=True)
    return sum(A[i] * B[i] for i in range(len(A)))

print(solution([1, 4, 2], [5, 4, 4]))
print(solution([1,2], [3,4]))


# a1 <= a2, b1 <= b2 라고 하면
# (같은 순서 합)-(엇갈린 합)
# = (a1*b1+a2*b2) - (a1*b2+a2*b1)
# = a1(b1-b2)-a2(b1-b2)
# = (a2-a1)(b2-b1) >= 0
# (같은 순서 합)-(엇갈린 합) >=0 즉, 엇갈린 합이 항상 작거나 같음
# A는 오름차순, B는 내림차순으로 정렬해서 반대로 짝을 만들면 최솟값이 나옴