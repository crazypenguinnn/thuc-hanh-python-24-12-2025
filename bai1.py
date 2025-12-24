def solution_ex1(arr, N, M):
    arr.sort()
    tong=0
    for i in range(M, N, M):
        tong +=arr[i]
    return tong
print(solution_ex1([4,2,1,3,5,9,6],7,3))
print(solution_ex1([7,6,5,4,3,2,1],7,3))
print(solution_ex1([8,6,3,3,4,1,5,7],8,2))