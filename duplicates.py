input = [8, 3, 8, 8, 2, 3, 9, 2, 5]

def find_duplicates(numbers):
    seen = []
    duplicates = []
    for num in numbers:
        if num not in seen:
            seen.append(num)
        else:
            if num not in duplicates:
                duplicates.append(num)
    duplicates.sort()
    return duplicates

def find_unique(numbers):
    seen = []
    duplicates = []
    unique = []
    for num in numbers:
        if num not in seen:
            seen.append(num)
        else:
            duplicates.append(num)
    for num in seen:
        if num not in duplicates:
            unique.append(num)
    unique.sort()
    return unique

print(find_duplicates(input))
print(find_unique(input))