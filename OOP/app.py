
# ! Class & Object , Constructor & destructor
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
        
#     def welcome(self):
#         print("Welcome Student",self.name)
        
#     def get_marks(self):
#         return self.marks
    
# s1 = Student("Rohit","78 ")
# s1.welcome()
# print(s1.get_marks())

# ? Create student class that takes name & marks of 3 subjects as arguments in constructor.Then create a method to print the average.

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
        
#     def get_avg(self):
#         sum = 0
#         for value in self.marks:
#             sum += value
#         print("Hii",self.name,"your avg score is :",sum/3)    
        
# s1 = Student("Rohit",[99,78,90])
# s1.get_avg()


# ? Create account class with 2 attributes - balance & account no.
# ? create method for debit,credit & printing the balance.

# class Account:
#     def __init__(self,bal,acc):
#         self.balance = bal
#         self.account_no = acc
        
#     def debit(self,amount):
#         self.balance -=amount
#         print("Rs.",amount,"was debited")
#         print("Total balance is :",self.get_balance())
        
#     def credit(self,amount):
#         self.balance +=amount
#         print("Rs.",amount,"was credited")
#         print("Total balance is :",self.get_balance())
        
#     def get_balance(self):
#         return self.balance
    
# acc1 = Account(10000,12345)
# acc1.debit(1000)
# acc1.credit(500)
# acc1.credit(40000)

# ? Destructor

# class Student:
#     def __init__(self):
#         print("Object Created")

#     def __del__(self):
#         print("Object Destroyed")

# s1 = Student()

# del s1


