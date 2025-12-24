import math
def solution_ex7(arr, N):
    gcd_list =[]
    for pair in arr:
        gcd_val = math.gcd(pair[0],pair[1])
        gcd_list.append(gcd_val)
    result = max(gcd_list)
    return result
print(solution_ex7([[15,20],[36,48],[12,7],[121,44],[39,65]],5))
print(solution_ex7([[356,78],[154,122],[38,190],[44,188],[365,245]],5))