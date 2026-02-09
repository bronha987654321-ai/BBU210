class Animal:
    # constructor
    def __init__(self, name):
        self.name = name

    # method
    def eat(self):
        print("Animal is eating")

    def sleep(self):
        print("Animal is sleeping")

# single inheritance
class Prey(Animal):
    def escape(self):
        print("Prey is escape")

# single inheritance
class Predator(Animal):
    def hunt(self):
        print("Predator is hunt")

# multi-level inheritance
class Eagle(Predator):
    def fly(self):
        print("Eagle is flying")

# multi-level inheritance
class Lion(Predator):
    def run(self):
        print("Lion is running")

# multiple inheritances (inherit from multi classes)
class Fish(Prey, Predator):
    def swim(self):
        print("Fish is swimming")

# Execution
fish = Fish(name="Bopich Sarika")
fish.eat()
fish.escape()
fish.hunt()
fish.swim()