N,K = map(int,input().split())
P = []
for i in range(N):
    a,b,c = map(int,input().split())
    P.append(a+b+c)

sorted_P = sorted(P,reverse =True)


result = ["No"]*N #1番目から結果を格納
c = 0
for pi in P:
    if pi + 300 >= sorted_P[K-1]:
        result[c] = "Yes"
    c += 1

print("\n".join(result))


