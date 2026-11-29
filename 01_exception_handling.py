# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     result = num1 / num2
#     print("Result:", result)
# except ValueError:
#     print("Error: Please enter valid numeric values.")
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero.")


# try:
#     num1 = float(input("enter any number: "))
#     num2 = float(input("enter any number: "))
#     result = num1/num2
#     print("Result: ",result)
# except ValueError:
#     print("Error: Please Enter Valid Numeric Value.")
# except ZeroDivisionError:
#     print("Error: Cannot Divide By Zero.")

# try:
#     num1 = float(input("Enter Any Number: "))
#     num2 = float(input("Enter Any Number: "))
#     result = num1/num2
# except ValueError:
#     print("Please Enter A Valid Number.")
# except ZeroDivisionError:
#     print("Division By Zero Is Invalid!.")


# try:
#     num1 = float(input("Enter A Number: "))
#     num2 = float(input("Enter A Number: "))
#     result = num1/num2
#     print("Result: ",result)
# except ValueError:
#     print("Error: Please Enter Numeric Values Only!")
# except ZeroDivisionError:
#     print("Error: Division By Zero Is Invalid!")

try:
    num1 = float(input("Enter A Number : "))
    num2 = float(input("Enter A Number : "))
    result = num1/num2
    print("Result: ",result)
except ValueError:
    print("Error: Please Enter Numeric Values Only!")
except ZeroDivisionError:
    print("Error: Please Enter Numeric Values Only!")