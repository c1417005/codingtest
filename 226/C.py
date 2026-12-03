"""
動的計画法
技i習得にかかった時間（最小値）はリストT_minで持つ。
Kを読み取ってT_min[K] + T[i] 

入力が木かグラフか
単なる木なら足し上げの方針でよかった。
グラフだとその線の本数だけ足してしまうので、重複が生まれる

"""

N = int(input())
Arts = []
for _ in range(N):
    Ti,Ki,*Ai = map(int,input().split())
    Arts.append([Ti,Ki,Ai])

T_min = [0] * (N+1)

for i in range(N):
    if not Arts[i][1]:
        T_min[i+1] = Arts[i][0]
    else:
        p = 0
        for j in Arts[i][2]:
            p += T_min[j]    
        T_min[i+1] = Arts[i][0] + p 

print(T_min[N])
