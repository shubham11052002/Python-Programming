try:
    num = int(input("Enter a number: "))
    print(100 / num)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Enter numbers only!")

finally:
    print("Program finished!")