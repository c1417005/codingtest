N = int(input())
A, B = [], []
for i in range(N):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)

t = 0
for i in range(N):
    t += A[i] / B[i]

t /= 2

ans = 0
for i in range(N):
    need = A[i] / B[i]

    if t >= need:
        t -= need
        ans += A[i]

    else:
        ans += t * B[i]
        break

print(ans)
