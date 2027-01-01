# class Father:
#     def house(self):
#         print("Father owns a house")

# class Son(Father):
#     def car(self):
#         print("Son owns a car")


# s1 = Son()

# s1.house()
# s1.car()


# ? A. Single inheritance


# class Animal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")


# d1 = Dog()

# d1.eat()
# d1.bark()



# ? B. Multiple inheritance

# class Father:
#     def skills1(self):
#         print("Father: Business skills")

# class Mother:
#     def skills2(self):
#         print("Mother: Cooking skills")

# class Child(Father, Mother):
#     def skills3(self):
#         print("Child: Programming skills")


# c1 = Child()

# c1.skills1()
# c1.skills2()
# c1.skills3()




# ? C. Multilevel inheritance

# class Grandfather:
#     def property(self):
#         print("Grandfather owns land")

# class Father(Grandfather):
#     def business(self):
#         print("Father runs a business")

# class Son(Father):
#     def education(self):
#         print("Son is studying IT")


# s1 = Son()

# s1.property()
# s1.business()
# s1.education()



# ? D. Hierarchical inheritance

# class Animal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# class Cat(Animal):
#     def meow(self):
#         print("Cat is meowing")


# d1 = Dog()
# c1 = Cat()

# d1.eat()
# d1.bark()

# c1.eat()
# c1.meow()


# ? E. Hybrid inheritance

# class A:
#     def show_A(self):
#         print("Class A")

# class B(A):
#     def show_B(self):
#         print("Class B")

# class C(A):
#     def show_C(self):
#         print("Class C")

# class D(B, C):
#     def show_D(self):
#         print("Class D")


# obj = D()

# obj.show_A()
# obj.show_B()
# obj.show_C()
# obj.show_D()



# ? super() function

class Father:
    def __init__(self):
        print("Father constructor")

class Son(Father):
    def __init__(self):
        super().__init__()
        print("Son constructor")


s1 = Son()