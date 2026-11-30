N,M = map(int,input().split())

S = [input() for _ in range(N)]


i,j = 0,0
t = ""

while i <= N-1 and j <= M-1:
    while j <= M-1:    
        if S[i][j] == "x":

            if j == M-1:#DとF逆
                t = "Faucet"
                break

            if i == N-1:
                t = "Drain"
                break


            if S[i][j+1] == "x":
                t = "Faucet"
                break
            elif S[i+1][j] == "x":
                t = "Drain"
                break
        j += 1

    if t:
        break
    
    i += 1


print(f"{t} {i+1 if t == "Drain" else j+1}")#DとF逆
# f-strの中で文字列は''使った方が安全


    
        
