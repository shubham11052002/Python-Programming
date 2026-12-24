# 1. Default Parameter
def greet(name="Shubham"):
    print("Hello", name)

greet()


# 2. Multiple Parameters
def student(name, age, city):
    print(name, age, city)

student("Shubham", 23, "Delhi")


# 3. Even or Odd
def check(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

check(10)


# 4. Find Maximum
def maximum(a, b):
    return max(a, b)

print(maximum(20, 30))