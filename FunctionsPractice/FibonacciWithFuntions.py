# 1. Factorial
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result

print(factorial(5))


# 2. Prime Number
def prime(num):
    if num < 2:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

print(prime(7))


# 3. Fibonacci Series
def fibonacci(n):
    a, b = 0, 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(7)


# 4. Sum of List
def total(numbers):
    result = 0

    for num in numbers:
        result += num

    return result

print(total([10, 20, 30, 40]))