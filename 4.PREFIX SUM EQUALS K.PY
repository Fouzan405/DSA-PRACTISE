def prefix(arr, k):
    current_sum = 0
    count = 0
    check = {0: 1}
    for num in arr:
        current_sum += num
        required = current_sum - k
        count += check.get(required, 0)
        check[current_sum] = check.get(current_sum, 0) + 1
    return count

print(prefix([1,2,3], 3))