class Grandfather:
    def grand(self):
        print("grandfather")
class Father(Grandfather):
    def father_one(self):
        print("father")

class Mother(Father):
    def son_one(self):
        print("mother")

class Son(Father, Mother):
    def son_one(self):
        print("son")

obj_1 = Son()
obj_1.son_one()
obj_1.mother()


class Animal:
    def animal(self):
        print("animal")
class Dog(Animal):
    def dog(self):
        print("dog")

class cat(Animal): 
    def cat(slef):
        print("cat")