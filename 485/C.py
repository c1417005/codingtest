"""
②右に探索。あればabs(i1 - i2)を返す
③左に探索。このとき②より遠くは探さない
④ ②と③の最小値を格納

↑だと間に合わないのでdpっぽく解く
"""

N = int(input())
C = list(map(int, input().split()))

L = [0] * N
for i in range(1, N):
    if C[i] == C[i - 1]:
        L[i] = L[i - 1]
    else:
        L[i] = i

R = [N - 1] * N
for i in range(N - 2, -1, -1):
    if C[i] == C[i + 1]:
        R[i] = R[i + 1]
    else:
        R[i] = i

ans = []
for i in range(N):
    d = N
    if L[i] > 0:
        d = min(d, i - (L[i] - 1))#大 - 小
    if R[i] < N - 1:
        d = min(d, R[i] + 1 - i)
    ans.append(d)#左右の最小値

print(*ans)
