######## write a program to remove the duplicate elements in the list
# li=eval(input("Enter a list: "))
# s=set(li)
# print("unique elements in the list are listed below:==>",s)
import string
from importlib.resources import read_text

#### write a program to remove the duplicate elements in the list , without changing the order.
# print(type(li))
# l1=[]
# for x in li:
#     if x not in l1:
#         l1.append(x)
# print(l1)

# class Solution:
#     def addDigits(self, num: int) -> int:
#         if num == 0:
#             return 0
#         if num < 0 :
#             return "invalid input, please enter a non-negative integer"
#         if num % 9 == 0:
#             return 9
#         return num % 9
#         # if num <= 0:
#         #     return 0
#         #
# a=Solution()
# num=int(input("Enter a number: "))
# print(" the sum of all the digits is:==>>",a.addDigits(num))


# class test:
#     @classmethod ## iif you use @classmethod you can call the definition using calss name directly.
#     def sum_of_list(self, list : int) -> int:
#         su=0
#         for i in list:
#             su=su+i
#         return su
# #a=test()
# n=eval(input("Enter a list of numbers: "))
# print("the sum of the list is===>>", + test.sum_of_list(n))


# def second_largest_tup(tup):
#     sorted_tup=sorted(tup)
#     print("\n")
#     print("original Tuple:-->\t",tup)
#     print("Sorted Tuple:-->\t",sorted_tup)
#     return sorted_tup[-2]
#
# tup=(1050,10,250,860,2250,1890,1990,2220,2230,8990,9999)
# second_largest=second_largest_tup(tup)
# print('*'*50+ '\tOUTPUT\t' +'*'*50)
# print("Second largest tuple:",second_largest)

# class check:
#     #@staticmethod
#     def issubstring(self,string1,string2):
#         if string1 =="" or string2==string1:
#             return True
#         j=0
#         for i in range(len(string2)):
#             if string2[i]==string1[j]:
#                 j=j+1
#                 #print(string2[j])
#                 #print(string1[i])
#                 if j==len(string1):
#                     return "string1 is present in string 2"
#         return False
#
# s=check()
# string1=(input("Enter a string1: "))
# string2=(input("Enter a string2: "))
# res=(s.issubstring(string1,string2))
# print(res)
# print(type(res))


# numbers=[2,10,4,22,35,6,99,55]
# n=sorted(numbers)
# print(n)
# n=[n[-1]]+ n[:len(numbers)-1]### if you cannot add the list element directly for ex n[-1] value is 35 cannot be add directly to concatenate so [] added
# print(n)
# n=[n[-1]]+ n[:len(numbers)-1]### if you cannot add the list element directly for ex n[-1] value is 35 cannot be add directly to concatenate so [] added
# print(n)

# j=0
# num=numbers[0]
# for i in numbers:
#     if i>=num:
#         num=i
# print(num)

# def rev_string(s):
#     return "is plaindrome:", s ,(s.lower()== s.lower()[::-1])
# string=input("Enter a string: ")
# print(rev_string(string))


#s=[1,2,8,9,10,11,6]
#t=[10,1,111,99,67,54,1,2,3,4]


# def rotate(nums, k):
#     n = len(nums)
#     k = k % n
#     print(k)
#
#     nums[:] = nums[-k:] + nums[:-k]
#     #print(nums)
#     print("sliced first half",nums[-k:])
#     print("sliced scond half",nums[:-k])
#     return nums



def rotate(nums, k):
    #n = len(nums)
    print("lenght of nums",len(nums))
    #k = k % len(nums)
    print("modulo of k", k)
    # print(k)

    nums[:] = nums[len(nums)-k:] + nums[:len(nums)-k]
    #print(nums)
    #print("sliced first half",nums[len(nums)-k:])
    #print("sliced scond half",nums[:len(nums)-k])
    return nums


l=[10,1,111,99,97,95,23]
print("original list",l)
l.sort(reverse=True)
print("sorted list",l)
s=rotate(l,1)
print(s)

# l=[10,1,111,99,67,54,1,2,3,4,66,88,98,109]
# print('*'*50)
# print(l)
# print(l[-2:])
# print(l[:-2])

numb=[0,9,1,3,4,5,2,7,6]
def missing_num(numb):
    lent=len(numb)
    for i in range(0,lent+1):
        #print(i)
        if i not in numb:
            #print(i)
            return i


numb=[0,1,2,4,5]
z=missing_num(numb)
print("the missing number in the list is: ",z)

def missing_num(numb):
    lent=len(numb)
    return (lent*(lent+1)//2-sum(numb))


numb=[0,1,2,3,4,5,6,8,7,9,10,12]
z=missing_num(numb)
print("the missing number in the list is: ",z)

def missing_num(numb):
    lent=len(numb)
    dict_freq={}
    for i in range(0,lent+1):
        dict_freq[i]=0
        print(dict_freq)
    for num in numb:
        dict_freq[num]=1
        print(dict_freq)
    for k,v in dict_freq.items():
        if v==0:
            return k

numb=[1,2,3,4,5,6,8,7,9,10,12,11,13,15]
z=missing_num(numb)
print("the missing number in the list is: ",z)