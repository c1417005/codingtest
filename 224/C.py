N = int(input())
X, Y = [], []
for i in range(N):
    x, y = map(int, input().split())
    X.append(x)
    Y.append(y)

ans = 0
#rangeは空でもエラーにならないのでこの書き方でOK
for i in range(N):
    for j in range(i+1,N):
        for k in range(j+1,N):
            if  not (X[i] == X[j] and X[j] == X[k] or Y[i] == Y[j] and Y[j] == Y[k]):
                ans += 1

print(ans)

