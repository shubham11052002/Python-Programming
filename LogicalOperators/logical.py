
age = 22
has_id = True

print(age >= 18 and has_id)
# True

print(age >= 18 or has_id)
# True

print(not has_id)
# False


# Membership

print("Membership operators ...")
fruits = ["apple", "banana", "mango", "kiwi", "pineapple"]

print("apple" in fruits)
# True

print("orange" in fruits)
# False

print("pineapple" not in fruits)
# True
