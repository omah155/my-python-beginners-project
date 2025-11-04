def classify_age(age):
    if age < 0:
        return "Invalid age"
    elif age <= 12:
        return "Child"
    elif age <= 19:
        return "Teen"
    elif age <= 64:
        return "Adult"
    else:
        return "Senior"

age = int(input("Enter your age: "))
print(classify_age(age))

def classify_age(age):
    return (
        (age < 0 and "Invalid age") or
        (age <= 12 and "Child") or
        (age <= 19 and "Teen") or
        (age <= 64 and "Adult") or
        "Senior"  # Default case
    )

    # come up with a statement as regard to this concept demostrated so far by python 
score = int(input("Enter your score: "))

def classify_score(score):
    if score > 90:
        return "distinction"
    elif score > 75:
        return "excellent"
    elif score > 65:
        return "Credit"
    elif score > 40:
        return "good"
    else:
        return "pass"

print(classify_score(score))