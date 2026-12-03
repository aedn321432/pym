def find_min(arr):
    min_idx = 0
    after_arr = []
    for i in range(len(arr)):
        for j in range(1, len(arr)):
            if arr[min_idx] > arr[i]:
                min_idx = j
        after_arr.append(arr[min_idx])
        del arr[min_idx]
    return after_arr


test_arr = [5, 3, 8, 1, 4]

foo_index = find_min(test_arr)
print("Sorted array: ", foo_index)


#교재
def srr_return(arr):
    n = len(arr)
    for i in range(0, n-1):
        min_idx = i
        for j in range(i+1, n):
            if arr[min_idx] > arr[j] :
                min_idx = j
        # temp = arr[i]
        # arr[i] = arr[min_idx]
        # arr[min_idx] = temp
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

foo = [5, 3, 8, 1, 4]
foo_index = srr_return(foo)
print(foo_index)