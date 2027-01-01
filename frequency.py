input = [7, 7, 3, 3, 3, 9, 9, 9, 4]

# Helper Functions

def count_occurences(numbers):
    num_count = {}
    for num in  numbers:
        if num not in num_count:
            num_count[num] = 1
        else:
            num_count[num] += 1
    return num_count

# Core Functions

def most_frequent(numbers):
    highest_count = None
    most_common = None
    num_count = count_occurences(numbers)
    for num, count in num_count.items():
        if highest_count is None or count > highest_count:
            highest_count = count
            most_common = num
        elif count == highest_count:
            if num < most_common:
                most_common = num
    return most_common

def least_frequent(numbers):
    num_count = count_occurences(numbers)
    lowest_count = None
    least_common = None
    for num, count in num_count.items():
        if lowest_count is None or count < lowest_count:
            lowest_count = count
            least_common = num
        elif count == lowest_count:
            if num > least_common:
                least_common = num
    return least_common

def first_unique_char(text):
    char_count = count_occurences(text)
    for char, count in char_count.items():
        if count == 1:
            return char
    return None

def two_sum(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            ans = numbers[i] + numbers[j]
            if ans == target:
                return [numbers[i], numbers[j]]

def find_pairs(numbers, target):
    results = []
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            ans = numbers[i] + numbers[j]
            if ans == target:
                results.append([numbers[i], numbers[j]]) 
    return results

def closest_pair(numbers):
    lowest_pair = []
    lowest_num = None
    if len(numbers) < 2:
        return None
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            answer = abs(numbers[i] - numbers[j])
            if lowest_num is None or answer < lowest_num:
                lowest_pair = [numbers[i], numbers[j]]
                lowest_num = answer
            elif answer == lowest_num:
                lowest_pair.sort()
                current_pair = [numbers[i], numbers[j]]
                current_pair.sort()
                if current_pair < lowest_pair:
                    lowest_pair = current_pair
    lowest_pair.sort()
    return lowest_pair

def two_sum_optimized(numbers, target):
    seen = {}
    for num in numbers:
        complement = target - num
        if complement in seen:
            answer = [complement, num]
            answer.sort()
            return answer
        seen[num] = True

print(closest_pair([10, 3, 20, 8, 15]))
print(closest_pair([]))
print(closest_pair([7]))
print(closest_pair([5, 3, 1]))

#print(find_pairs([1, 2, 3, 4, 5], 6))
#print(two_sum([2, 7, 11, 15], 13))
#print(two_sum([3, 5, 8], 6))
#print(two_sum([3, 3, 8], 6))

#print(first_unique_char("swiss"))# Returns "w"
#print(first_unique_char("aabb"))   # Returns None
#print(first_unique_char("hello"))  # Returns "h"
#print(first_unique_char("aabbcddce"))

# Find the most frequent number; return the smallest if tied.
#print(most_frequent(input))

# Find the least frequent number; return the largest if tied.
#input = [7, 7, 3, 3, 3, 9, 9, 9, 4, 5]
#print(least_frequent(input))

numbers = [4, 6, 3, 8]
target = 11

print(two_sum_optimized(numbers, target))