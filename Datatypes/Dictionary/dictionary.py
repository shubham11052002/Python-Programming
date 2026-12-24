student = {
    "name": "Shubham",
    "age": 23,
    "city": "Delhi"
}

# Access
print(student.get("name"))

# Add
student["course"] = "Python"

# Update
student.update({"age": 24})

# Remove
student.pop("city")

# Get all keys
print(student.keys())

# Get all values
print(student.values())

# Get all items
print(student.items())

# Check key
print("name" in student)

# Length
print(len(student))