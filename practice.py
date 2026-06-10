# class Test:
#     a=10
#     def __init__(self):
#         print(self.a) ### inside the constructor using the self or class name.
#         print(Test.a)
#     def m1(self):
#         print(self.a) ### inside the instance method using the self or class name we can access static variable
#         print(Test.a)
#     @classmethod
#     def m2(cls):
#         print(cls.a)
#         print(Test.a)
#     @staticmethod
#     def m3():
#         #print(cls.a) # static method does not contain the self
#         print(Test.a)  ##accessing inside the static method using class name
# t=Test()
# t.m1()
# t.m2()
# t.m3()
#
# #####===========
#
# class Test:
#     a=99
#     b=100
#     @classmethod
#     def m4(cls):
#         cls.b=500
#         #del cls.a
#         #print(cls.a,cls.b,Test.a)
#         print(Test.a,Test.b,Test.a)
#     def m5(self):
#         print(self.a,self.b)
#
# Test.m4()
# Test.a=999
# Test.m4()
# print(Test.b)
# t=Test()
# print(Test.b)
# print(Test.__dict__)
# #print(Test.a)

#### static implementation of bank example....
# import sys
# class Customer:
#     Bankname="Durga Bank pvt LTD,Hyderbad"
#     def __init__(self,name,Balance=0.0):
#         self.name=name
#         self.Balance=Balance
#     def deposit(self,amount):
#         #Balance=Balance+amount
#         self.Balance=self.Balance+amount
#         print("the blance is:",self.Balance)
#     def withdraw(self,amount):
#         if amount>self.Balance:
#             sys.exit()
#         self.Balance = self.Balance - amount
#         print("After withdraw Balance is:",self.Balance)
#
# print("Wlcome to ",Customer.Bankname)
# print("* "*50)
# name=input("Enter your name:")
# c=Customer(name)
# while True:
#     print("d-Deposit\nw-Withdraw\nE-Exit")
#     option=input("Enter your option:")
#     if option =="d" or option =="D":
#         amt=int(input("Enter the amount to Deposit:"))
#         c.deposit(amt)
#     elif option =="w" or option =="W":
#         amt=int(input("Enter the amount Withdraw:"))
#         c.withdraw(amt)
#     elif option =="e" or option =="E":
#         print("Thanks for visiting..",Customer.Bankname," see you next time")
#         sys.exit()
#
#     else:
#         print("Please enter a valid option")


# class Student():
#     student_is_present=True
#
#     def __init__(self,Class_teacher_name,name,age,rollno,marks):
#         self.name=name
#         self.age=age
#         self.rollno=rollno
#         self.marks=marks
#         self.Class_teacher_name=Class_teacher_name
#     def display(self):
#         print("class_teacher_name:",self.Class_teacher_name)
#         print("The student name is :",self.name)
#         print(" The student age is :",self.age)
#         print(" The student roll no is :",self.rollno)
#         print(" The student marks is :",self.marks)
#
#     def grade(self):
#         if self.marks >=90:
#             print(" Grade A")
#         elif self.marks >=80:
#             print(" Grade B")
#         elif self.marks >=70:
#             print(" Grade C")
#         elif self.marks >=50:
#             print(" Grade D ")
#         elif self.marks >=40:
#             print(" {} obtained Grade is E".format(self.name))
#         else:
#             print("{} obtained Grade is Fail".format(self.name))
#             #print("The student grade is :",self.grade)
#
# n=int(input("Enter number of students:"))
# for i in range(n):
#     class_teacher_name=input("Enter Class Teacher Name:")
#     name=input("Enter student name:")
#     age=int(input("Enter student age:"))
#     rollno=int(input("Enter student roll no:"))
#     marks=int(input("Enter student marks:"))
#     s=Student(class_teacher_name,name,age,rollno,marks)
#     s.display()
#     #grade=int(input("Enter student grade:"))
#     s.grade()
#     print()

# class Test:
#     count=0
#
#     def __init__(self):
#         Test.count=Test.count+1
#         #return(self.count)
#     @classmethod
#     def count_objects(cls):
#         print("the number of objects created:",cls.count)
#
# #s=noofObjects()
# t1=Test()
# t2=Test()
# Test.count_objects()
# t3=Test()
# t4=Test()
# t5=Test()
# Test.count_objects()


#
# class Employee:
#     def __init__(self,name,esal,empno):
#         self.name=name
#         self.esal=esal
#         self.empno=empno
#     def display(self):
#         print("emp Name",self.name)
#         print("emp salary",self.esal)
#         print("emp no",self.empno)
#
# class Test:
#     def modify(emp):
#         emp.esal=emp.esal+10000
#         emp.display()
#
# e=Employee("raju",350000,1232)
# #emp.display()
# Test.modify(e)
# l=Employee("ramesh",3600,1242)
# l.display()
# Employee.display(l)


# class Outer:
#     def __init__(self):
#         print("Outer class called")
#     class inner:
#         def __init__(self):
#             print("Inner class called")
#         def m1(self):
#             print("m1 method called")
#
# # o=Outer()
# # i=o.inner()
# # i.m1()
#
# o=Outer().inner().m1()


class student:
    def __init__(self):
        self.name="Durga"
        self.db=self.Dob()

    def display(self):
        print("studnet name is :",self.name)

    class Dob:
        def __init__(self):
            self.dd=10
            self.mm=5
            self.yy=1947
        def display(self):
            print("the date of birth is {}/{}/{}".format(self.dd,self.mm,self.yy))

print_name=student()
print_name.display()
print_dob=print_name.db
print_dob.display()


# class Human:
#     def __init__(self):
#         self.name="sunny"
#         self.head=self.Head()
#         self.brain=self.Brain()
#
#     def display(self):
#         print("human name is :",self.name)
#
#     class Head:
#         def talk(self):
#             print("talking......")
#     class Brain:
#         def think(self):
#             print("thinking.....!!!@@@!!!")
#
# h=Human()
# h.display()
# h.head.talk()
# h.brain.think()
#
# import gc
# print(gc.isenabled())
# gc.disable()
# print(gc.isenabled())
# gc.enable()
# print(gc.isenabled())

# class car:
#     def __init__(self,name,model,year):
#         self.name=name
#         self.model=model
#         self.year=year
#
#     def display(self):
#         print("car name is :",self.name)
#         print("car model is :",self.model)
#         print("car year is :",self.year)
#
# class Employee:
#     def __init__(self,name,salary,car):
#         self.name=name
#         self.salary=salary
#         self.car=car
#
#     def display(self):
#         print("employee name is :",self.name)
#         print("employee salary is :",self.salary)
#         print("=======employee car is ==========")
#         self.car.display()
#
#
# c=car("mercedes","c-class","1947")
# e=Employee("arun",10000,c)
# e.display()


class P:
    a=10
    def __init__(self):
        self.b=20
    def m1(self):
        print("parent instance method")
    @classmethod
    def m2(cls):
        print("parent class method")
    @staticmethod
    def m3():
        print("parent static method")

class C(P):
    def __init__(self):
        self.b=999
        super().__init__()
        print(super().a)
        super().m1()
        super().m2()
        super().m3()
    @classmethod
    def m1(cls):
        super(C,cls).__init__(cls)
        super(C,cls).m1(cls)
        #
        super().m2()
        super().m3()

c=C()
c.m1()