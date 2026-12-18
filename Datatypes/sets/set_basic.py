
# 1. Creating a Set

numbers = {10, 20, 30, 40, 50}

print(numbers)


# 2. Creating an Empty Set

my_set = set()

print(my_set)


# 3. Duplicate Values

numbers = {10, 20, 10, 30, 20, 40}

print(numbers)  # Duplicates are removed


# 4. Set with Different Data Types

data = {"Shubham", 22, 75.5, True}

print(data)


# 5. Checking Data Type

print(type(numbers))


# 6. Finding Length

print(len(numbers))


# 7. Checking Elements

fruits = {"Apple", "Mango", "Banana"}

print("Mango" in fruits)
print("Orange" not in fruits)


# 8. Loop Through Set

for fruit in fruits:
    print(fruit)
