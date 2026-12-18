
# Tuple packing
student = "Shubham", 22, "Delhi"

print(student)

# Tuple unpacking
name, age, city = student

print(name)
print(age)
print(city)

# Convert tuple into list
numbers = (10, 20, 30, 40)

my_list = list(numbers)

# Add element
my_list.append(50)

# Update element
my_list[0] = 100

# Remove element
my_list.remove(30)

# Convert back into tuple
numbers = tuple(my_list)

print(numbers)

# Loop through tuple
fruits = ("Apple", "Mango", "Banana")

for fruit in fruits:
    print(fruit)

# Nested tuple
students = (
    ("Rahul", 21),
    ("Aman", 23)
)

print(students[0][0])
