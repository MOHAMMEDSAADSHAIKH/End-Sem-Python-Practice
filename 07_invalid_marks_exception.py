# class InvalidMarksError(Exception):
#     pass
# try:
#     marks = int(input("Enter Marks Between (0 - 100) : "))
#     if marks < 0 or marks > 100:
#         raise InvalidMarksError("Marks Must Be Between 0 and 100.")
# except ValueError:
#     print("Error: Please Enter Integer Values Only!")
# except InvalidMarksError as e:
#     print("Custom Error : ",e)
# else:
#     print("Valid Marks Enterd: ",marks)
# finally:
#     print("Execution Completed!")


# class InvalidMarksError(Exception):
#     pass
# try:
#     marks = int(input("Enter You Marks (0 - 100): "))
#     if marks > 100 or marks < 0:
#         raise InvalidMarksError("Marks Must Be Between 0 - 100 Only")
# except ValueError:
#     print("Please Enter Integer Values Only!")
# except InvalidMarksError as e:
#     print("Custom Error : ",e)
# else:
#     print("Valid Marks Entered: ",marks)    
# finally:
#     print("Routine Checkup Completed!")

# class InvalidMarksError(Exception):
#     pass
# try:
#     marks = int(input("Enter Marks Between 0 and 100: "))
#     if marks<0 or marks>100:
#         raise InvalidMarksError("Marks Must Be Between 0 and 100 Only!")
# except ValueError:
#     print("Error : Please Enter Integer Values Only!")
# except InvalidMarksError as e:
#     print("Custom Error : ",e)
# else:
#     print("Valid Marks Entered: ",marks)
# finally:
#     print("Routine Checkup Completed!")

# class InvalidMarksError(Exception):
#     pass
# try:
#     marks = int(input("Enter Your Marks: "))
#     if marks<0 or marks>100:
#         raise InvalidMarksError("Marks Must Be Between 0 and 100 Only!")
# except ValueError:
#     print("Please Enter Numeric Values Only!")
# except InvalidMarksError as e:
#     print("Custom Error : ",e)
# else:
#     print("Valid Marks Entered! : ",marks)
# finally:
#     print("Routine Checkup Comepleted !")



# class InvalidMarksError(Exception):
#     pass
# try:
#     marks = int(input("Enter Your Marks: "))
#     if marks < 0 or marks > 100:
#         raise InvalidMarksError("Marks Must Be Between 0 and 100 Only!")
# except ValueError:
#     print("Please Enter Numeric Values Only!")
# except InvalidMarksError as e:
#     print("Custom Error : ",e)

# else:
#     print("Valid Marks Entered: ",marks)

# finally:
#     print("Routine Checkup Completed!")
    

# class InvalidMarksError(Exception):
#     pass
# try:
#     marks = int(input("Enter Your Marks : "))
#     if marks < 0 or marks > 100:
#         raise InvalidMarksError("Makrs Must Be Between 0 and 100 Only!")
# except ValueError:
#     print("Please ENter Integer Values Only!")
# except InvalidMarksError as e:
#     print("Custom Error: ",e)

# else:
#     print("Valid Marks Entered : ",marks)

# finally:
#     print("Routine Checkup Completed!")
    


class InvalidMarksError(Exception):
    pass
try:
    marks = int(input("Enter Your Marks : "))
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Please Enter Marks Between 0 and 100 Only")
except ValueError:
    print("Please Enter Numeric Values Only")
except InvalidMarksError as e:
    print("Custom Error : ",e)

else:
    print("Valid Marks Entered: ",marks)

finally:
    print("Routine Checkup Completed!")