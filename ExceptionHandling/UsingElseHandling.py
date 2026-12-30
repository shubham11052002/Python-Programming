try:
    num = int(input("Enter a number: "))
    print("Number:", num)

except ValueError:
    print("Invalid input!")

else:
    print("Program executed successfully!")