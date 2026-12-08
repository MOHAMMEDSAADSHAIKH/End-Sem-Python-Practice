# class Person:
#     def __init__(self, name):
#         self.name = name

#     def show_name(self):
#         print("Name:", self.name)

# class Student(Person):
#     def __init__(self, name, course):
#         super().__init__(name)
#         self.course = course

#     def show_course(self):
#         print("Course:", self.course)

# s = Student("Saad", "BCA")
# s.show_name()
# s.show_course()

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
#         print(f"Course: {self.course}")
# s1 = Student("Mohammed Saad Shaikh","MCA")
# s1.show_name()
# s1.show_course()
    

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def display(self):
#         print(f"Name : {self.name}")
#         print(f"Marks : {self.marks}")
# s1 = Student("Saad",100)
# s1.display()

# class Bikes:
#     def __init__(self,name,color):
#         self.name = name
#         self.color = color
#     def display(self):
#         print(f"Name : {self.name} , Color : {self.color}")
# b1 = Bikes("KTM","Black - Orange")
# b1.display()

# class Person:
#     def __init__(self,name):
#         self.name = name
#     def show_name(self):
#         print(f"Name : {self.name}")
# class Student(Person):
#     def __init__(self,name,course):
#          super().__init__(name)
#          self.course = course
#     def show_course(self):
#         print(f"Course: {self.course}")
# s1 = Student("Mohammed Saad","BCA")
# s1.show_name()
# s1.show_course()

    

# class Person:
#     def __init__(self,name):
#         self.name = name
#     def show_name(self):
#         print("Name: ",self.name)
# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course = course
#     def show_course(self):
#         print("Course: ",self.course)
# s1 = Student("Mohammed Saad Shaikh","MCA")
# s1.show_name() 
# s1.show_course() 

# print("Parameterized Constructor")
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def display(self):
#         print(f"Name : {self.name}, Marks : {self.marks}")
# s1 = Student("Mohammed Saad Shaikh",100)
# s1.display()

# print("Inheritance Code")

# print("Pararmeterized Constructor")
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def display(self):
#         print(f"Name : {self.name}, Marks : {self.marks}")
# s1 = Student("Saad",100)
# s1.display()


# print("Code For Inheritence")
# class Person:
#     def __init__(self,name):
#         self.name = name
#     def show_name(self):
#         print("Name : ",self.name)
# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course = course
#     def show_course(self):
#         print("Course : ",self.course)
# s1 = Student("Mohammed Saad Shaikh","MCA")
# s1.show_name()
# s1.show_course()

# print("Code For Inheritence")
# class Person:
#     def __init__(self,name):
#         self.name = name
#     def show_name(self):
#         print("Name : ",self.name)
# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course = course
#     def show_course(self):
#         print("Course: ",self.course)

# s1 = Student("Mohammed Saad Shaikh","BCA")
# s1.show_name()
# s1.show_course()
       
# class Person:
#     def __init__(self,name):
#         self.name = name
#     def show_name(self):
#         print("Name : ",self.name)
# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course = course
#     def show_course(self):
#         print("Course : ",self.course)
# s1 = Student("Mohammed Saad Shaikh","MCA")
# s1.show_name()
# s1.show_course()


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
# s1 = Student("Mohammed Saad Shaikh","MCA")
# s1.show_name()
# s1.show_course()

class Person:
    def __init__(self,name):
        self.name = name
    def show_name(self):
        print(f"Name : {self.name}")
class Student(Person):
    def __init__(self,name,course):
        super().__init__(name)
        self.course = course
    def show_course(self):
        print(f"Course : {self.course}")
s1 = Student("Mohammed Saad Shaikh" , "BCA")
s1.show_name()
s1.show_course()