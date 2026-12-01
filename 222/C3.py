N, M = map(int, input().split())
A = [input() for _ in range(2 * N)]

beat = {('C','P'),('P','G'),('G','C')}

win = [0]*(2*N)
order = list(range(2*N)) 

for r in range(M):
    for i in range(N):
        a = 2*i
        b = 2*i + 1
        ha = A[a][r]
        hb = A[b][r]

        if (ha,hb) in beat:
            win[a] += 1
        elif (hb,ha) in beat:
            win[b] += 1

    order.sort(key = lambda x:(-win[x],x))

for p in order:
    print(p+1)
