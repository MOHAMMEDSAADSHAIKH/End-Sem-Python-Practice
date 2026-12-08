# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner          # Public
#         self._account_type = "Savings"  # Protected
#         self.__balance = balance    # Private

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

#     def get_balance(self):
#         return self.__balance

# acc = BankAccount("Meera", 5000)
# acc.deposit(1500)
# print(acc.owner, "-", acc.get_balance())


# print("Parameterized Constructor")
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def display(self):
#         print(f"Name : {self.name} | Marks : {self.marks}")
# s1 = Student("Mohammed Saad Shaikh",100)
# s1.display()

# class Person:
#     def __init__(self,name):
#         self.name = name
#     def show_name(self):
#         print(f"Name : {self.name}")
# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course = course
#     def show_course(self):
#         print(f"Course : {self.course}")
# s1 = Student("Mohammed Saad Shaikh","BCA")
# s1.show_name()
# s1.show_course()

# class BankAccount:
#     def __init__(self,owner,balance):
#         self.owner = owner #public
#         self._account_type = "Savings" #protected
#         self.__balance = balance #private

#     def deposit(self,amount):
#         if amount > 0:
#             self.__balance += amount

#     def get_balance(self):
#         return self.__balance

# acc = BankAccount("Saad",10000)
# acc.deposit(1200)
# print(acc.owner, "-" ,acc.get_balance())


# class BankAccount:
#     def __init__(self,owner,balance):
#         self.owner = owner #public
#         self._account_type = "Savings"
#         self.__balance = balance
#     def deposit(self,amount):
#         if amount > 0 :
#             self.__balance += amount
#     def get_balance(self):
#         return self.__balance

# acc = BankAccount("Mohammed Saad Shaikh",10000)
# acc.deposit(9000)
# print(acc.owner,"-",acc.get_balance())


# class BankAccount:
#     def __init__(self,owner,balance):
#         self.owner = owner#public
#         self._account_type = "Savings"
#         self.__balance = balance
#     def deposit(self,amount):
#         if amount > 0:
#             self.__balance += amount
#     def get_balance(self):
#         return self.__balance
# acc = BankAccount("Moin",90000)
# acc.deposit(10000)
# print(acc.owner,"-",acc.get_balance())

class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self._account_type = "Savings"
        self.__balance = balance
    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
    def get_balance(self):
        return self.__balance

acc = BankAccount("Mohammed Saad Shaikh",100000)
acc.deposit(90000)
print(acc.owner,"-",acc.get_balance())