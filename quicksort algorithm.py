def quick_sort(int_list):
    if not int_list:
        return []
    elif len(int_list) == 1:
        return int_list
    else:
        first = int_list[0]
        left = []
        right= []
        mid = []
        for i in int_list:
            if i < first:
                left.append(i)
            elif i > first:
                right.append(i) 
            elif i == first:
                mid.append(i)
        full_left = quick_sort(left)
        full_right = quick_sort(right)
        return full_left+mid+full_right

print(quick_sort([20, 3, 14, 1, 5]))
print(quick_sort([83, 4, 24, 2]))
print(quick_sort([4, 42, 16, 23, 15, 8]))
print(quick_sort([87, 11, 23, 18, 18, 23, 11, 56, 87, 56]))
