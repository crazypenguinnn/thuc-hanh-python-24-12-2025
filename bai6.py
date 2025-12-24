def solution_ex6(arr, N):
    dem_so_lan = {}
    for sot in arr:
        if sot in dem_so_lan:
            dem_so_lan[sot] += 1
        else:
            dem_so_lan[sot] = 1    
    ket_qua = -1
    max_count = 0
    for ma_so, so_lan in dem_so_lan.items():
        if so_lan > max_count:
            max_count = so_lan
            ket_qua = ma_so
        elif so_lan == max_count:
            if ma_so > ket_qua:
                ket_qua = ma_so         
    return ket_qua
example6_1 =[1,2,3,4,4,5,6,7,7,8,9,9,9,9,10]
example6_2 =[1,1,4,4,8,8,8,8,9,9,9,9,1,4,4,4,5,3,2,2,1,4,8,7]
example6_3 = [3,3,3,3,3,5,5,5,5,5,9,9,9,9,9,11,11,11,11,11]
print(solution_ex6(example6_1, 15))
print(solution_ex6(example6_2, 24))
print(solution_ex6(example6_3,20))
