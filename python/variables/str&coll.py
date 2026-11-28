# dict inside dict
students = {
    "student1": {"name": "Ravi", "marks": 85},
    "student2": {"name": "Priya", "marks": 90}
}
print(students["student1"])
print(students["student2"]["marks"])

# list
fruits = ["apple", "banana", "mango", "apple"]
# Access
print(fruits[0])
print(fruits[-1])
# Add
fruits.append("grape")
fruits.insert(1, "kiwi")
print(fruits)
# Update
fruits[0] = "orange"
print(fruits)
# Remove
fruits.remove("banana")
fruits.pop()
print(fruits)
# List methods
print(len(fruits))
print(fruits.count("apple"))
# Slicing
nums = [10, 20, 30, 40, 50]
print(nums[1:3])
# List comprehension
squares = [x**2 for x in range(1, 6)]
print(squares)

# tuple
colors = ("red", "green", "blue", "red")
# Access
print(colors[0])
print(colors[-1])
# Tuple methods
print(len(colors))
print(colors.count("red"))
print(colors.index("green"))
# Slicing
print(colors[1:3])
# Tuple unpacking
point = (3, 7)
x, y = point
print(x)
print(y)
# Check item
print("blue" in colors)

# set
numbers = {1, 2, 3, 4, 3}
# Print set (duplicates removed)
print(numbers)
# Add
numbers.add(5)
print(numbers)
# Remove
numbers.remove(2)
numbers.discard(10)
print(numbers)
# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
print("Symmetric difference:", a ^ b)
# Check item
print(3 in numbers)
# Length
print(len(numbers))

# dictnory
student = {
    "name": "Ravi",
    "age": 20,
    "marks": 85
}
# Access
print(student["name"])
print(student.get("age"))
# Add
student["city"] = "Bangalore"
print(student)
# Update
student["marks"] = 90
print(student)
# Remove
student.pop("age")
print(student)
# Dictionary methods
print(student.keys())
print(student.values())
print(student.items())
# Loop through dictionary
for key, value in student.items():
    print(key, value)
# Nested dictionary
students = {
    "s1": {"name": "Priya", "marks": 90},
    "s2": {"name": "Rohan", "marks": 85}
}
print(students["s1"]["name"])
print(students["s2"]["marks"])