class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("say hello", self.name)

dog = Dog("tommy",5)
dog.bark()

dog2 = Dog("jerry", 3)
dog2.bark()
dog3 = Dog("max", 2)
dog3.bark() 