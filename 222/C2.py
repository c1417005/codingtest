N, M = map(int, input().split())
A = [input() for _ in range(2 * N)]

beats = {("G", "C"), ("C", "P"), ("P", "G")}#勝ち負けの基準

#勝ち数と順位は別で持つ。
win = [0] * (2 * N)
order = list(range(2 * N))

for r in range(M):
    for k in range(N):
        a = order[2 * k]
        b = order[2 * k + 1]
        ha = A[a][r]
        hb = A[b][r]
        
        
        if (ha, hb) in beats:
            win[a] += 1
        elif (hb, ha) in beats:
            win[b] += 1

    #複数条件のsort
    order.sort(key=lambda x: (-win[x], x))

for p in order:
    print(p + 1)
