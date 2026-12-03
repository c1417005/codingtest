N = int(input())
X, Y = [], []
for i in range(N):
    x, y = map(int, input().split())
    X.append(x)
    Y.append(y)

ans = 0
for i in range(N):
    for j in range(i+1,N):
        #傾きが同じ -> 一直線と判断するため
        dx1 = X[j] - X[i]
        dy1 = Y[j] - Y[i]
        for k in range(j+1,N):
            dx2 = X[k] - X[j]
            dy2 = Y[k] - Y[j]
            if dx1 * dy2 != dy1 * dx2: #割り算の式から掛け算の式へ
                ans += 1
print(ans)