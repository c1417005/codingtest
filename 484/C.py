N = int(input())
A = list(map(int,input().split()))
B = list(map(int,input().split()))

result = "Yes"
if set(A) != set(B):
    result = "No"

i,j = 0,0
err = 0

while i < N-1 and j < N-1 and result == "Yes":
    if A[i] == B[j]:
        i += 1
        j += 1

    else:
        if A[i+1] == B[i]:
            i += 1
            j += 1
        else:
            result = "No"
