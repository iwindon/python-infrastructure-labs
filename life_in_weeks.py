import math

age = int(input("What is your age: "))

def life_in_weeks(age):
    weeks_so_far = age * 52
    weeks_total = 90 * 52
    remaing_weeks = weeks_total - weeks_so_far
    return remaing_weeks

results = life_in_weeks(age)

print(f"You have {results} weeks remaining, choose wisely.")
