N, M = map(int, input().split())
S = [input() for _ in range(N)]

for i in range(N):
    if S[i] == "x" * M: #ある行が全部x
        print("Faucet",i+1)
        break

else:
    for j in range(M):
        if S[0][j] == "x": #Faucetは候補から消えてる、列の特定
            print("Drain",j+1)
            break