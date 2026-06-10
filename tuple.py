import math
#from intr import *
#from intr import find_rev
import intr
t=() ## declare a empty tuple
print(type(t))


a=10
b=20
c=30
d=40

t=a,b,c,d ##===> tuple packing
print(t)

z=10,30,40,50,70,80,90,100
a,b, *c=z  ###### tuple unpacking  you can assign some elements remaining elements can be stored using *c variable in list
print(a,b,c)

# t=eval(input("Enter the tuple values:"))
# sum=0
# l=len(t)
# for i in t:
#     sum+=i
# print("the sum of tuple values is:",sum)
# print("the average of tuple values is:",sum/l)
####=========below code will run for in built fucntions======================
'''print(" the sum without code or in built function:", sum(t))
print("the average of tuple values without code or in built function:",sum(t)/len(t))'''


class ip:
    def validateIPv4(self, IP):
        nums = IP.split(".")

        if len(nums) != 4:
            return "Neither"
        else:
            return "IPv4"

        # for x in nums:
        #     if len(x) == 0 or len(x) > 3:
        #         return "Neither"
        #     if not x.isdigit():
        #         return "Neither"
        #     if int(x) < 0 or int(x) > 255:
        #         return "Neither"
        #
        # return "IPv4"


a = ip()
s = "192.168.1.1"
print(a.validateIPv4(s))

list1=[-220,-1,0,10,45,78,99,100]
n=intr.find_rev(list1)
print(n)
l=intr.find_min(list1)
print(l)
