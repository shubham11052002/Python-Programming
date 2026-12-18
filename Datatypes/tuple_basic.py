
# Creating a tuple
numbers = (10, 20, 30, 40, 50)

print("Original Tuple:", numbers)

# Accessing elements
print(numbers[0])
print(numbers[1])
print(numbers[-1])

# Slicing
print(numbers[1:4])
print(numbers[:3])
print(numbers[::-1])

# Length
print(len(numbers))

# Checking elements
print(20 in numbers)
print(100 not in numbers)

# Joining tuples
t1 = (10, 20, 30)
t2 = (40, 50, 60)

print(t1 + t2)

# Repeating tuple
print(t1 * 3)
