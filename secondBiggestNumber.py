arr = [15, 15, 5, 10, 4, 20, 21,25]

def second_biggest_number(arr):
    arr2 = []
    
    for num in arr:
        if num in arr2:
            continue
        else:
            arr2.append(num)
    
    # print(arr2)
    if len(arr2) <= 1:
        return None
    
    arr_sorted = sorted(arr2)
    print(arr_sorted)
    return arr_sorted[-2]
    
print(f"Second biggest number is {second_biggest_number(arr)}")
