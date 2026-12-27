arr = [10, 20, 30, 40, 50, 60]
target = 40
low = 0
high = len(arr) - 1
found = False
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        print(mid)
        found = True
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
if found == False:
    print(-1)
