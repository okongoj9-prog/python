

def replaceElements(arr):
    for i in range(len(arr)):
        max_val = -1
        for j in range(i + 1, len(arr)):
            if arr[j] > max_val:
                max_val = arr[j]
        arr[i] = max_val
    return arr

print(replaceElements(3, 9, 2, 5))