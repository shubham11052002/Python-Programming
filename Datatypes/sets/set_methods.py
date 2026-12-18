
# Creating a Set

fruits = {"Apple", "Mango", "Banana"}

print("Original Set:", fruits)


# 1. Add - Add one element

fruits.add("Orange")

print(fruits)


# 2. Update - Add multiple elements

fruits.update(["Grapes", "Kiwi"])

print(fruits)


# 3. Remove - Remove an element

fruits.remove("Mango")

print(fruits)


# 4. Discard - Remove an element safely

fruits.discard("Orange")

print(fruits)


# 5. Pop - Remove a random element

fruits.pop()

print(fruits)


# 6. Copy - Create a copy

new_fruits = fruits.copy()

print(new_fruits)


# 7. Clear - Remove all elements

fruits.clear()

print(fruits)
