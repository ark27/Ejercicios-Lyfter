class Animal:
    def __init__(self,name):
        self.name = name

    def speak (self):
        return "hace un sonido"

class Dog(Animal):
    def speak (self):
        return "Guau"

class Cat(Animal):
    def speak (self):
        return "Miau"

def main(): 

    animal = Animal("Chester")
    print(f"{animal.name} {animal.speak()}")

    dog = Dog("Moncho")
    print (f"{dog.name} hace {dog.speak()}")

    cat = Cat("Garfield")
    print(f"{cat.name} hace {cat.speak()}")

if __name__ == "__main__":
    main()