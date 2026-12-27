arr = [2, 1, 5, 1, 3, 2]
k = 3
max_sum = 0
for i in range(len(arr) - k + 1):
    current_sum = 0
    for j in range(i, i + k):
        current_sum = current_sum + arr[j]
    if current_sum > max_sum:
        max_sum = current_sum
print("Maximum Sum:", max_sum)
