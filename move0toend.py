arr = [0, 4, 0, 2, 7, 0, 9]
index = 0
for i in range(len(arr)):
    if arr[i] != 0:
        temp = arr[index]
        arr[index] = arr[i]
        arr[i] = temp
        index = index + 1
print(arr)
