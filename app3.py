 # Method 1: Using curly braces
student = {
    "name": "oma johnson",
    "age": 26,
    "major": "Computer Science",
    "gpa": 4.8,
    "courses": ["Data Structures", "Algorithms", "Database Systems"]
}

# Method 2: Using dict() constructor
employee = dict(
    name="jessica Smith",
    position="Software Engineer",
    salary=5000,
    skills=["Python", "JavaScript", "SQL"]
)

# Method 3: Creating an empty dictionary
empty_dict = {}

# Accessing values
print(student["name"])  # Output: oma johnson
print(employee["position"])  # Output: Software Engineer
print(employee["name"])

# Using get() method (safer as it returns None if key doesn't exist)
print(student.get("age"))  # Output: 26
print(student.get("address"))  # Output: None

# Accessing nested values
print(student["courses"][1])  # Output: Algorithms
print(employee["skills"][2])