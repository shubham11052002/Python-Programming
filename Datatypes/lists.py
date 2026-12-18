# List is collection of items  eg. : marks, score, subjects
marks = [34,56,45,45,45]
print(marks, type(marks))


fruits = ["apple", "banana", "mango", "orange"]

# Access using index
print(fruits[0])     # apple
print(fruits[-1])    # orange

# Slicing
print(fruits[0:2])   # apple, banana

# Update
fruits[1] = "grapes"
print(fruits)

# Add items
fruits.append("kiwi")
fruits.insert(1, "papaya")
fruits.extend(["lemon", "cherry"])

# Remove items
fruits.remove("mango")
fruits.pop()
del fruits[0]

# Methods
print(fruits.index("grapes"))
print(fruits.count("grapes"))

fruits.sort()
fruits.reverse()
new_fruits = fruits.copy()

print(fruits)
