# ? A. getattr()

# class Student:
#     name = "Rohit"
#     age = 21


# s1 = Student()

# print(getattr(s1, "name"))
# print(getattr(s1, "age"))


# ? B. setattr()

# class Student:
#     name = "Rohit"


# s1 = Student()

# setattr(s1, "age", 21)

# print(s1.name)
# print(s1.age)


# ?C. hasattr()


# class Student:
#     name = "Rohit"
#     age = 21


# s1 = Student()

# print(hasattr(s1, "name"))
# print(hasattr(s1, "salary"))



# ? E. isinstance()

# class Student:
#     pass


# s1 = Student()

# print(isinstance(s1, Student))
# print(isinstance(10, int))
# print(isinstance("Hello", str))


# ? F. issubclass()

# class Animal:
#     pass

# class Dog(Animal):
#     pass


# print(issubclass(Dog, Animal))
# print(issubclass(Animal, Dog))


# ? G. dir()

# class Student:
#     def __init__(self):
#         self.name = "Rohit"

#     def display(self):
#         print(self.name)


# s1 = Student()

# print(dir(s1))



# ? H. vars()

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# s1 = Student("Rohit", 21)

# print(vars(s1))


# ? I. callable()

# def greet():
#     print("Hello")

# print(callable(greet))
# print(callable(100))


# ? J. type()


# class Student:
#     pass


# s1 = Student()

# print(type(s1))
# print(type(10))
# print(type("Python"))


# ! Real-world reflection example

class Student:
    def __init__(self):
        self.name = "Rohit"
        self.course = "BSc IT"


s1 = Student()

fields = ["name", "course", "city"]

for field in fields:
    if hasattr(s1, field):
        print(field, ":", getattr(s1, field))
    else:
        print(field, "is not available")