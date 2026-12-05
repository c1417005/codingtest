# ABC228 C レビュー（可読性）

> 正しさの問題（答えがずれるケースがある）は `228_C.html`。ここは読みやすさだけ。

## 1. 「K 位の点」に名前をつけて、ループの外に出す

```python
for pi in P:
    if pi + 300 >= P[K-1]:
```

`P[K-1]` が「何の値か」が読み取れない。
→ 意味のある名前で、ループの前に1回だけ求める。

```python
border = sorted_P[K-1]   # K 位の人の点（ボーダー）
for pi in P:
    if pi + 300 >= border:
```

名前がつくと、`P` と `sorted_P` の取り違えにも気づきやすい（今回のバグ）。

英単語：
- **border / borderline**：合格ライン、境界
- **threshold**：しきい値

## 2. 300 に名前をつける

```python
MAX_SCORE = 300   # 4日目の満点
if pi + MAX_SCORE >= border:
```

数字だけだと「なぜ 300？」が読み取れない（マジックナンバー）。

## 3. 手動のカウンタ c → enumerate か、そもそも不要

```python
c = 0
for pi in P:
    ...
    result[c] = "Yes"
    c += 1
```

- `c` は入力の `a, b, c` と同じ名前。上書きしていて紛らわしい。
- 添字が欲しいなら `enumerate`：

```python
for i, pi in enumerate(P):
    if pi + MAX_SCORE >= border:
        result[i] = "Yes"
```

- 添字すら不要。順に append すればよい：

```python
result = []
for pi in P:
    result.append("Yes" if pi + MAX_SCORE >= border else "No")
```

## 4. 命名

| 今 | 候補 | 理由 |
|---|---|---|
| `P` | `total` / `scores` | 中身は3日間の**合計点**。問題文の P（各日の点）と意味が違う |
| `sorted_P` | `ranked` / `sorted_total` | 降順＝順位順であることが伝わる |
| `pi` | `score` | `pi` は円周率に見える |
| `for i in range(N)` の `i` | `_` | 使っていない |

## 5. 入力の合計は1行で

```python
a, b, c = map(int, input().split())
P.append(a + b + c)
```
↓
```python
P.append(sum(map(int, input().split())))
```

`a, b, c` の名前が不要になり、3 の `c` の衝突も消える。

## 6. 細かい書式

- `reverse =True` → `reverse=True`（キーワード引数の `=` の周りに空白を入れない。PEP 8）

## 7. よい点

- 出力を `"\n".join` でまとめて1回で出している。N が大きいとき速い。
- 降順ソートで K 位を取る、という方針自体は正しい。
