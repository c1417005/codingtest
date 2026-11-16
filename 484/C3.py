N = int(input())
A = list(map(int,input().split()))
B = list(map(int,input().split()))

if A == B:
    print("Yes")

else:
    l = 0
    while A[l] == B[l]:
        l += 1

    r = N-1
    while A[r] == B[r]:
        r -= 1

    is_left_rotate = A[l+1:r+1] == B[l:r] and A[l] == B[r]
    is_right_rotate = B[l+1:r+1] == A[l:r] and A[r] == B[l]

    print("Yes" if is_left_rotate or is_right_rotate else "No")
