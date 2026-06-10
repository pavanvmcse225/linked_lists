# print("om namaha ganganapataye namaha \n om namha rajarajeshwari namha \n om namha shiva sai subramanya deva namaha \n " * 108)
import sys
from stat import ST_ATIME
from symtable import Class
from sys import argv

# x=int(input("enter the emp number:\n"))
# y=input("enter the name:\n")
# z=eval(input("is he married or not:\n"))
#
#
# print("the employee details\n",'*'*50)
# print("emp No:\n",x)
# print("emp Name:\n",y)
# print("married or No :\n",z)
# ("emp marriage status")


# s='10 20 30 40'
# l=s.split()
# print(l)

#s='10,20,30,40'


##############
# print("the first argument is the file :\n ",argv[0].upper())
# s=argv[1:]
#
# print(" The list of arguments :\n",s)
#
# sum=0
# for i in s:
#     n=int(i)
#     sum=sum+n
# print("The sum of arguments  is :",sum)

# lst=eval(input("enter the list:"))
# sum=0
# i=1
# while i<=lst:
#     sum=sum+i
#     i=i+1s
# print("The sum of arguments  is :",sum)


# name=""
# i=0
# while name != "sunny" and i<=10:
#     name = input("Enter your name:")
#     i=i+1 #print("the name is : ",name)
    ##print("Your count limit :",i)


# while True:
#     name=input("Enter your name:")
#     #i=i+1
#     passw=input("Enter your password:")
#     if name == "sunny" and  passw == 'durga':
#         print(" the username and password are correct")
#         break
#     else:
#         print("entered  username and  password are not correct, re-enter valid credentials")
#         continue


# while True:
#     name=str(argv[1]).lower()#input("Enter your name:")
#     passw=str(argv[2]).lower()#input("Enter your password:")
#     if name == "sunny" and  passw == 'durga':
#         print(" the username and password are correct")
#         break
#     else:
#         print("Entered  username and  password are not correct, re-enter valid credentials")
#         break



# s=input("enter the character:\t").lower()
# print(s)
# i=0
# for ch in s:
#     print(" the character is at index   : {}  and character is : {}".format(i,ch.upper()))
#     i=i+1

# n=int(input("enter the number:"))
# #i=1
# for i in range(n):
#     #symbol=str(input("enter the symbol:"))
#     print('*'*n)
    #break
    #print()

# s=int(input("enter the number:"))
# for i in range(s):
#    for j in range(s):
#         print(chr(65+i) + " " + " ",end="")
#    print()

# s=int(input("enter the number:"))
# for i in range(s):
#     print(chr(65+i) + " " + " ", end="")
#     '''print(chr(65-i))'''
   # for j in range(s):
   #      print(chr(65+i) + " " + " ",end="")
   # print()
##======================================
# def fact(i):
#        result = 1
#        while i>1:
#            result = result * i
#            i -= 1
#        return result
#i=int(argv[1:])
# i=argv[1:] ####### arguments comes from command line in string format
# print(" the list of argumensts:" ,i,end="\n\n")
# for s in i:
#     z=int(s) # converting string format arguments to int form
#     print("*"*50)
#     print(" the factorial of number {} is :{}".format(z,fact(z)),end="\n\n")
# print("*"*50,end="\n\n")
##########================================================================================


# class Student:
#     def __init__(self, name,rollno,marks):
#         self.name = name
#         self.rollno = rollno
#         self.marks = marks
#     def Talk(self):
#         print("the name of the student is :{}".format(self.name))
#         print("the roll number is : {} ".format(self.rollno))
#         print("the marks of the studen is : {}".format(self.marks),end="\n\n")
# #s1=Student(argv[1],argv[2],argv[3])
# s1=Student("arjun",100,900)
# s2=Student("arun",101,100)
# s1.Talk()
# s2.Talk()
# s1.__init__("arjun",100,900)
#
# strn = "geEksforGEeks"
# print(set(list(strn)))
# print(len(set(strn)))

# def remove_duplicates(strn):
#     seen = set()
#     listn = []
#     for x in strn:
#         if x not in seen:
#             listn.append(x)
#             print("the listn list is:" ,listn)
#             seen.add(x)
#             print(" the seen list is :" ,seen)
#     return listn
# print(remove_duplicates("HaPpyNewYear"))




# class Test:
#     def __init__(self,name ,rollno,marks):
#         self.name = name
#         self.rollno = rollno
#         self.marks = marks
#     def info(self):
#         print("the name of the student is :{}".format(self.name))
#         print("the roll number is : {} ".format(self.rollno))
#         print("the marks of the studen is : {}".format(self.marks))
#
# list_of_students=[]
# #m=Test()
# while True:
#         name=input("please enter your name:\t")
#         rollno=input("please enter your roll number:\t")
#         marks=input("please enter your marks:\t")
#         #list_of_students.append(Test(name,rollno,marks))
#         m=Test(name,rollno,marks)
#         list_of_students.append(m)
#         ch=input("Do you want to add one more student data if so please enter your choice yes or no:\t\t")
#         if ch=="NO".lower():
#             break
#
# print(" all students information:\n\n",end="")
# print('#'*40)
# for s in list_of_students:
#     s.info()
#     print()


# class Target:
#     collegeName="SDM"
#     def __init__(self, name,rollnum):
#         self.name = name
#         self.rollnum = rollnum
#
#     ##instance method which is uses self variables
#     def stduentInfo (self):
#         print("The student name is :\t{} \nRoll number is :\t\t{} \ncollege NAME is:\t\t{}".format(self.name,self.rollnum,Target.collegeName))
#
#     ## class method
#     @classmethod
#     def collegeinfo(cls):
#         print("CollegeName is: \t\t ",cls.collegeName)
#
# stud=Target("Pavan",'SDMCSE421')
# stud.stduentInfo()
# Target.collegeinfo()


# class Statistics:
#     a=300
#     b=400
#     def __init__(self):
#         self.a=100
#         self.b=200
#     def shw_daata(self):
#         print(self.a)
#         print(self.b)
#     @classmethod
#     def hide(cls):
#         print(cls.a)
#         print(Statistics.b)
#
# stat=Statistics()
# stat.shw_daata()
# Statistics.hide()
# stat.a=900
# stat.b=700
# print("*"*5)
# stat.shw_daata()
#
# Statistics.a=111
# Statistics.b=222
# print("*"*5)
# print(Statistics.a)
# print(Statistics.b)
# stat.shw_daata()



# class Customer:
#     ''' Durga Bank application with static variable example '''
#     BankName="Durga Bank"
#     def __init__(self, name, balance=0.0):
#         self.name = name
#         self.balance = balance
#         Customer.BankName = self.BankName
#
#     def deposit(self,amount):
#         self.balance += amount
#         print(" the balance is:\t",self.balance)
#
#     def withdraw(self,amount):
#         if amount > self.balance:
#             print(" the balance is in sufficient:\t")
#             sys.exit()
#
#         self.balance =self.balance - amount
#         print(" the balance is:\t",self.balance)
#
# #c=Customer()
# print("**"*50)
# print("welcome to the {}".format(Customer.BankName))
# name=input("Please enter the Customer name:\t")
# c=Customer(name)
# while True:
#
#     print("choose options below")
#     option=input("d-Deposit\nw-Withdraw\ne-exit\n")
#     if option.lower() == 'd':
#         amount=float(input("Please enter the amount:\t"))
#         c.deposit(amount)
#     elif option.lower() == "w" :
#         amount=float(input("Please enter the amount:\t"))
#         c.withdraw(amount)
#     elif option.lower() == "e" :
#         print("thanks for Banking with us")
#         sys.exit()
#     else:
#             print("Please enter valid option")





# class Stud:
#     collegename="SDM college of Engineering and Technolgy"
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#
#     def display (self):
#         print(" *********************the student details are listed below************")
#         print(" student name is :",self.name)
#         print(" student marks is :",self.marks)
#         self.grade()
#         #print(Stud.collegename)
#         #self.collegeinfo()
#
#     @classmethod
#     def collegeinfo (cls):
#         print("CollegeName is:",cls.collegename)
#
#
#     def grade(self):
#         if self.marks >= 70:
#             print("{} is from {}  college and Grade is Third Grade".format(self.name.upper(),Stud.collegename.upper()))
#         elif self.marks >= 50:
#             print("{} your Grade is Third grade".format(self.name.upper()))
#         elif self.marks >= 35:
#             print("{} your Grade is Third grade".format(self.name.upper()))
#         else:
#             print("you are failed")
# n=int(input("enter the number of students :"))
# for i in range(n):
#     name=input("Enter student name:")
#     marks=int(input("Enter marks:"))
#     s=Stud(name,marks)
#     s.display()

str_to_find_occurence=input("Enter a string to find occurence: ")
d={}
#i=1
for x in str_to_find_occurence:
    d[x]=d.get(x,0)+1
print(sorted(d.items()))
    #print("{} occured {} times".format(x.upper(),d[x])) ### incremental no of occurences and prints
# Sort based on reverse of Values
val_based_rev = {k.upper(): v for k, v in sorted(d.items(), key=lambda item: item[1], reverse=True)}
print("The highest occurences string shows first in the dictionary : {}".format(val_based_rev))
# Sort based on reverse of Values
val_based_non_rev = {k.upper(): v for k, v in sorted(d.items(), key=lambda item: item[1])}
print(("the  incremental of occurence's of string items: {}".format( val_based_non_rev)))

for k,v in ((d.items())):  # for each item iterate through dictionary
    #print(k.upper(), "occured" ,v, "times")## counts and prints no of times it occured
    print("{} occured {} times".format(k.upper(),v))
    #print(d.items())

#i=i+1


class two_sum:
    def li_st(self, nums , target : int):
        l=len(nums)

        for i in range(l):
            for j in range(i+1,l):
                if nums[i]+nums[j] == target:
                    return "sum list elements:==>",nums[i], nums[j], "sum posiotions:===>",i,j, "target is ",target

nums=[2,11,6,7,8]
a=two_sum()
print(a.li_st(nums,10))
print(a.li_st(nums,17))
n=a.li_st(nums,17)
print(*n)
for item in n:
    print(item)
    # a, b, c, d,target = n
    # print("the sum list elements:==> ",a,b)
    # print("the sum list elements:==>",c,d)
    # print("the sum list pos elements:==>",target)
    # # print("the sum list  pos elements:==>",d)
    # print("the target is:==>",target)

print([] or 0 or True or 19)
print( " " == "")
p="py"
print(p*0 == p * False)

a=['a','b','c','a','a','c','d','e']
s=list(dict.fromkeys(a))
print(s)

































