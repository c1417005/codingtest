N = int(input())
C = list(map(int, input().split()))

L = [0] * N
for i in range(1, N):
    if C[i - 1] == C[i]:
        L[i] = L[i - 1]
    else:
        L[i] = i

# [0,0,2,3,3,3]
# [-,-,2,3,3,3]

R = [N - 1] * N
for i in range(N - 2, -1, -1):
    if C[i + 1] == C[i]:
        R[i] = R[i + 1]
    else:
        R[i] = i
# [1,1,2,-,-,-]

ans = []
for i in range(N):
    d = N
    if L[i] > 0:
        d = min(d, i - (L[i] - 1))
    if R[i] < N - 1:
        d = min(d, (R[i] + 1) - i)
    ans.append(d)
    
print(*ans)
