K = int(input())
A = set(map(int,input().split()))

print(min(A) if (9 in A) else -1)