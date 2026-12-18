
# Creating Two Sets

set1 = {10, 20, 30, 40, 50}
set2 = {40, 50, 60, 70, 80}


# 1. Union - Combine both sets

print(set1.union(set2))

# OR

print(set1 | set2)


# 2. Intersection - Common elements

print(set1.intersection(set2))

# OR

print(set1 & set2)


# 3. Difference - Elements in set1 but not set2

print(set1.difference(set2))

# OR

print(set1 - set2)


# 4. Symmetric Difference - Elements in either set, but not both

print(set1.symmetric_difference(set2))

# OR

print(set1 ^ set2)


# 5. Subset - Check if all elements exist in another set

a = {10, 20}
b = {10, 20, 30, 40}

print(a.issubset(b))


# 6. Superset - Check if a set contains another set

print(b.issuperset(a))


# 7. Disjoint - Check if two sets have no common elements

x = {1, 2, 3}
y = {4, 5, 6}

print(x.isdisjoint(y))
