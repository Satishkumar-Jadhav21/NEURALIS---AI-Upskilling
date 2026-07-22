import numpy as np

# Define the structure (data types)
student_dtype = [
    ('name', 'U20'),      # String (maximum 20 characters)
    ('age', 'i4'),        # Integer
    ('weight', 'f4')      # Float
]

# Create the structured array
students = np.array([
    ("Satish", 22, 65.5),
    ("Rahul", 20, 60.2),
    ("Priya", 21, 55.8),
    ("Anjali", 19, 50.4)
], dtype=student_dtype)

print("Original Structured Array:")
print(students)

# Sort the array by age
sorted_students = np.sort(students, order='age')

print("\nSorted by Age:")
print(sorted_students)