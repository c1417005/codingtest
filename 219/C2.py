X = input()
N = int(input())
names = [input() for _ in range(N)]

names.sort(key = lambda name : [X.index(c) for c in name])

print("\n".join(names))