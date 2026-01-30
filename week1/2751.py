import sys
input = sys.stdin.readline

length = int(input())
arr = [ 0 for _ in range(length) ]
for i in range(length):
    arr[i] = int(input())

def merge_sort(array):
    if len(array) == 1:
        return array
    mid = len(array) // 2
    left = array[:mid]
    right = array[mid:]

    left_sort = merge_sort(left)
    right_sort = merge_sort(right)
    return merge(left_sort, right_sort)

def merge(left, right):
    result = []
    k = l = 0
    while k < len(left) and l < len(right):
        if left[k] <= right[l]:
            result.append(left[k])
            k += 1
            continue
        if left[k] > right[l]:
            result.append(right[l])
            l += 1
            continue
    result += left[k:]
    result += right[l:]
    return result

arr = merge_sort(arr)
for i in range(len(arr)):
    print(arr[i])
    