# Parent class
class Animal:
    def move(self):
        print("This animal moves in some way.")

# Child classes overriding move()
class Dog(Animal):
    def move(self):
        print("Dog is running 🐕")

class Bird(Animal):
    def move(self):
        print("Bird is flying 🐦")

class Fish(Animal):
    def move(self):
        print("Fish is swimming 🐟")


# Create objects
dog = Dog()
bird = Bird()
fish = Fish()

# Polymorphism in action
animals = [dog, bird, fish]

for a in animals:
    a.move()
