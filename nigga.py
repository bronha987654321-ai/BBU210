class Animal:
    # constructor
    def __init__(self, name):
        self.name = name

    # methods
    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Prey(Animal):
    def escape(self):
        print(f"{self.name} is escaping")

class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

# Creating instances
rabbit = Prey("Rabbit")
lion = Predator("Lion")

# Executing methods
rabbit.sleep()
lion.eat()