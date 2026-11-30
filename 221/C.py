import itertools

N = input()
m = len(N)//2

result = []
for p in itertools.permutations(N):

    x = "".join(p)

    for c in range(1,m+1):
        a,b = x[:c],x[c:]
        
        if a[0] == "0" or b[0] == "0":
            continue #breakとcontinueの使い分け
        result.append(int(a) * int(b))
        

print(max(result))




