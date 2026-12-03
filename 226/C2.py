N = int(input())
Arts = []
for _ in range(N):
    Ti,Ki,*Ai = map(int,input().split())
    Arts.append([Ti,Ki,Ai])

need = [False]*(N+1)
need[N] = True

#逆順でループを回して技Nに必要な技をリストアップ
for i in range(N-1,-1,-1):
    if need[i+1]:
        for j in Arts[i][2]:
            need[j] = True

#必要な技のTを足していく。
ans = 0
for i in range(N):
    if need[i+1]:
        ans += Arts[i][0]

print(ans)