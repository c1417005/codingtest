N,M = map(int,input().split())
B = []
for i in range(N):
    b = list(map(int,input().split()))
    B.append(b)

result = "Yes"
flag = "OK"

if (B[0][0] - 1) % 7 + M > 7:          # 横幅の条件
    result = "No"

for i in range(N):
    for j in range(M):
        #インデックスエラー回避のため、存在条件を頭にいれて0~M-1まで探索できるようにする
        if j > 0 and (B[i][j-1] + 1 != B[i][j]):
            flag = "NG"
            result = "No"
            break

        if i > 0 and (B[i-1][j] +7 != B[i][j]):
            flag = "NG"
            result = "No"
            break 

    if flag == "NG":
        break

print(result)

