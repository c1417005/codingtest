N,W = map(int,input().split())
cheese = [tuple(map(int,input().split())) for _ in range(N)]
cheese.sort(key = lambda x:-(x[0]))

value = 0
for c in cheese:
    a,b = c
    while W > 0 and b > 0:
        value += a
        b -= 1
        W -= 1

"""
ans = 0
for a, b in cheese:
    take = min(b, W) # 在庫と残り容量の小さい方
    ans += a * take
    W -= take
    if W == 0:
        break
"""
        

print(value)