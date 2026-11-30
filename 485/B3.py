N, M = map(int, input().split())
S = [input() for _ in range(N)]

for i in range(N):
    if S[i] == "x" * M:
        print("Faucet", i+1)
        break

else:
    for j in range(M):
        if S[0][j] == "x":
            print("Drain", j +1)
            break