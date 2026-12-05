'''
dpで解く
dp[i][w] = v
i 種類までのチーズで、重さw に詰めていく。「おいしさ」vを格納する

'''

N,W = map(int,input().split())
value,weight = [],[]
for _ in range(N):
    a,b = map(int,input().split())
    value.append(a)
    weight.append(b)


dp = [[0]*(W+1) for _ in range(N+1)]
for i in range(N):
    for w in range(W+1):  # 変更: range(W) だと w=W が更新されず dp[N][W] が 0 のまま
        if w >= weight[i]:
            dp[i+1][w] = max(dp[i][w], dp[i][w - weight[i]] + value[i])
        else:
            dp[i+1][w] = dp[i][w]
print(dp[N][W])


