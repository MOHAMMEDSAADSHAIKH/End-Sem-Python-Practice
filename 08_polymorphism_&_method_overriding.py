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

class Animal:
    def speak(self):
        print("Animal Makes A Generic Sound")
class Dog(Animal):
    def speak (self):
        # super().speak()
        print("Dog Barks: Bark!")
class Cat(Animal):
    def speak (self):
        print("Cat Meows: Meow!")
pet = [Animal(),Dog(),Cat()]
for pets in pet:
    pets.speak()
