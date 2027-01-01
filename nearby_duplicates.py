def nearby_duplicate(numbers, k):
    seen = {}
    for index, num in enumerate(numbers):
        if num not in seen:
            seen[num] = index
        else:
            diff = index - seen[num]
            if diff <= k:
                return True
            else:
                seen[num] = index
    return False

print(nearby_duplicate([5, 2, 8, 2], 3))  # True
print(nearby_duplicate([1, 2, 3, 1, 1], 1))  # True
print(nearby_duplicate([1, 2, 3, 1], 2))     # False
