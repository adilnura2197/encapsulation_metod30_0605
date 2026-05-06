class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self._breed = breed

    def bark(self):
        print("Woof")

    def eat(self):
        print("Eating...")

    def sleep(self):
        print("Sleeping...")


d1 = Dog("Rex", 3, "Bulldog")

d1.bark()
d1.eat()
d1.sleep()
