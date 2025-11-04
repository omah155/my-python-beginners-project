# Solve this challenge and observe something very key:
# name = input("what is your name?")
# age = input("how old are you)


# print("my name is" +name+ "and you will be 50 in " + (yearsto50) + " years


from datetime import datetime

name = input("What is your name? ")
age = input("How old are you? ")

# Convert age to integer and calculate years until 50
current_age = int(age)
years_to_50 = 50 - current_age

# Get current year
current_year = datetime.now().year
year_when_50 = current_year + years_to_50

print(f"Hello {name}, you will be 50 in the year {year_when_50} (that's in {years_to_50} years!)")
