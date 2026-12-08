# class Animal:
#     def speak(self):
#         print("Animal makes a generic sound")

# class Dog(Animal):
#     def speak(self):
#         print("Dog barks: Woof!")

# class Cat(Animal):
#     def speak(self):
#         print("Cat meows: Meow!")

# # Demonstrating Method Overriding & Polymorphism
# pets = [Animal(), Dog(), Cat()]

# for pet in pets:
#     pet.speak()

# class Animal:
#     def speak (self):
#         print("Animal Makes A Generic Sound!")
# class Dog(Animal):
#     def speak(self):
#         print("Dog Barks: Bark!")
# class Cat(Animal):
#     def speak (self):
#         print("Cat Meows: Meow!")
# pet = [Animal(),Dog(),Cat()]
# for pets in pet:
#     pets.speak()

# class Animal:
#     def speak (self):
#         print("Animal Makes A Generic Sound!")
# class Dog(Animal):
#     def speak (self):
#         # super().speak()
#         print("Dog Barks: Bark!")
# class Cat(Animal):
#     def speak(self):
#         print("Cat Meows: Meow!")
# pet = [Animal(),Dog(),Cat()]
# for pets in pet:
#     pets.speak()
# print("Parameterized Constructor")

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def display(self):
#         print(f"Name : {self.name} : Marks : {self.marks}")
# s1 = Student("Mohammed Saad Shaikh",100)
# s1.display()
# print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")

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
#         print(f"Course : {self.course}")
# s1 = Student("Mohammed Saad Shaikh","BCA")
# s1.show_name()
# s1.show_course()
# print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")




# class Animal:
#     def speak(self):
#         print("Animal Makes A Generic Sound")
# class Dog(Animal):
#     def speak (self):
#         # super().speak()
#         print("Dog Barks: Bark!")
# class Cat(Animal):
#     def speak (self):
#         print("Cat Meows: Meow!")
# pet = [Animal(),Dog(),Cat()]
# for pets in pet:
#     pets.speak()



# class Animal:
#     def speak (self):
#         print("Animal Makes A Generic Sound")
# class Dog(Animal):
#     def speak(self):
#         print("Dog Barks : Bark")
# class Cat(Animal):
#     def speak(self):
#         print("Cat Meows: Meow")
# pet = [Animal(),Dog(),Cat()]
# for pets in pet:
#     pets.speak()


# class Animal:
#     def speak(self):
#         print("Animal Makes A Generic Sound")
# class Dog(Animal):
#     def speak(self):
#         # super().speak()
#         print("Dog Barks : Bark!")
# class Cat(Animal):
#     def speak(self):
#         print("Cat Meows: Meow")
# pet = [Animal(),Dog(),Cat()]
# for pets in pet:
#     pets.speak()
print("Code For Polymorphism")
class Animal:
    def speak(self):
        print("Animal Makes A Generic Sound!")
class Dog(Animal):
    def speak(self):
        print("Dog Barks : Bark")
class Cat(Animal):
    def speak(self):
        print("Cat Meows : Meow")
pet = [Animal(),Dog(),Cat()]
for pets in pet:
    pets.speak()
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
print("Code For Inheritence")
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
s1 = Student("Mohammed Saad Shaikh","BCA")
s1.show_name()
s1.show_course()
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")

print("Code For Polymorphism")
class Animal:
    def speak(self):
        print(f"Animal Makes A Generic Sound!")
class Dog(Animal):
    def speak(self):
        print(f"Dog Barks : Bark!")
class Cat(Animal):
    def speak(self):
        print("Caat Meows : Meow!")
pet = [Animal(),Dog(),Cat()]
for pets in pet:
    pets.speak()