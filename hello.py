class Animal:
    def __init__(self, name):
        self.name = name
        self.is_pet = True

    def eat(self):
        return f"{self.name} is eating"

class Dog(Animal):
    def __init__(self,name, breed):
        super().__init__(name)
        self.breed = breed      # Dog-specific attribute
    
    def describe(self):
        return f"{self.name} is a {self.breed}"

class Cat(Animal):
    def meow(self):
        return f"{self.name} says meow"

# Or with named arguments (clearer)
poodle = Dog("paok",breed="Poodle")

cat1 = Cat("Tesla")

print(poodle.describe())  # Buddy is a Golden Retriever
print(poodle.is_pet)      # True (inherited from Animal)
print(poodle.eat())
print(cat1.meow())