N = int(input())
A = list(map(int,input().split()))
B = list(map(int,input().split()))

if A == B:
    print("Yes")

else:
    l = 0
    while A[l] == B[l]: # 始めに食い違う位置を特定
        l += 1 # while の条件から、while を抜けたlの値が求めたい位置
    

    r = N - 1
    while A[r] == B[r]: # 最後に食い違う位置を特定
        r -= 1

    #実際に配列を作って判定するのは無駄なので、論理式で書いてしまう。
    left_rotate = A[l+1 : r + 1] == B[l:r] and A[l] == B[r] #論理式。left_rotateにはTrue/Falseが返る。
    right_rotate = A[l : r] == B[l+1:r+1] and A[r] == B[l] 
                                            #挿入する数字が相手と合うか


    print("Yes" if left_rotate or right_rotate else "No")
