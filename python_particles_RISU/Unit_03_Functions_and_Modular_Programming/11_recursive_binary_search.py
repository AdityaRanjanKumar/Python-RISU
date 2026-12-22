def binary_search(arr, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)

nums = [4, 9, 15, 22, 31, 45, 60]
print("Index of 31:", binary_search(nums, 31, 0, len(nums) - 1))
print("Index of 10:", binary_search(nums, 10, 0, len(nums) - 1))
