n = 5
arr = [1, 2, 4, 5]
for i in range(1, n + 1):
    found = False
    for j in range(len(arr)):
        if arr[j] == i:
            found = True
            break
    if found == False:
        print("Missing Number:", i)
        break
