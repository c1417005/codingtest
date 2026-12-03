# ABC226 C レビュー（可読性）

> 正しさの問題（答えがずれるケースがある）は `226_C.html` に書いた。ここは読みやすさだけ。

## 1. 添字で中身を取り出している

```python
Arts[i][0]   # 何？
Arts[i][1]   # 何？
Arts[i][2]   # 何？
```

`[0]` が時間、`[2]` が前提技、と覚えていないと読めない。

**案A：リストを分ける**
```python
time = [0] * (N + 1)
prereq = [[] for _ in range(N + 1)]
```
→ `time[i]`, `prereq[i]` と書ける。

**案B：取り出すときに名前をつける**
```python
t, k, a = Arts[i]
```

## 2. 0 始まりと 1 始まりが混ざっている

```python
Arts[i]        # 技 i+1 の情報（0 始まり）
T_min[i+1]     # 技 i+1 の値（1 始まり）
T_min[j]       # j は技番号（1 始まり）
```

同じ技を指すのに `i` と `i+1` が混在。
入力の技番号が 1 始まりなので、**全部 1 始まりにそろえる**。

```python
for i in range(1, N + 1):
```

## 3. 命名

| 今 | 候補 | 理由 |
|---|---|---|
| `Arts` | `skills` | art は「芸・武術全体」の意味が強い。1つ1つの技は skill / technique |
| `Ti, Ki, Ai` | `t, k, a` | Python の変数は小文字が慣習（PEP 8）。問題文の記号に合わせるなら小文字で |
| `Ai`（`*` で受けたリスト） | `prereq` | 中身は「前提技の番号の一覧」。複数あることも名前で示す |
| `j`（`for j in Arts[i][2]`） | `p` / `pre` | `j` は添字に見える。実際は技の番号 |
| `p`（合計） | `total` | `p` だと何の値か分からない |
| `T_min` | 修正後は `needed` など | 修正後は「必要かどうか」を持つ（html 参照） |

英単語：
- **prerequisite**（略 prereq）：前提条件。「習得に先に必要な技」
- **needed / required**：必要な
- **skill / technique**：技

## 4. 使っていない値

`Ki` は `if not Arts[i][1]` でしか使っていない。
前提が 0 個なら `Ai` は空リストで、合計ループは 0 回 → 結果は同じ。
→ if/else を消せる。使わない値は `_` で受ける。

```python
t, _, *prereq = map(int, input().split())
```

## 5. 合計は sum() で 1 行

```python
p = 0
for j in Arts[i][2]:
    p += T_min[j]
```
↓
```python
total = sum(T_min[p] for p in prereq)
```

## 6. よい点

- 冒頭の docstring で方針を書いている。考えを先に言葉にする習慣はそのまま続けるとよい。
- `Ti, Ki, *Ai = ...` で可変長の行を受けているのは適切。
