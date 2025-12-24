def solution_ex4(arr, N, M):
    current_sum = sum(arr[:M])
    max_sum = current_sum
    min_sum = current_sum
    for i in range(1,N - M + 1):
        current_sum = current_sum - arr[i-1] + arr[i + M - 1]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < min_sum:
            min_sum = current_sum
            
    return max_sum - min_sum
print(solution_ex4([3,1,1,4,5,9],6,3))
print(solution_ex4([3,1,1,4,5,9],6,2))