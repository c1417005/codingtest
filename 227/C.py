N = int(input())
ans = 0

a = 1

while a * a * a <= N:
    b = a
    while a * b * b <= N:
        ans += N / (a * b) - b + 1
        b += 1
    a += 1

print(ans)
