X = input()
N = int(input())
names = [input() for _ in range(N)]

# for n in names:
#     for s in n:
#         sorted(names,key = lambda s:X.index(s))

names.sort(key=lambda name:[X.index(c) for c in name])
#names から1個渡す -> その名前でfor回してXのインデックスのリストを返す
#そのリストで比較

print("\n".join(names))