from abc import abstractmethod, ABC
#from importlib.resources import abc

from abc import*

##from abc import *

class Vechile:
    @abstractmethod
    def m1(self):
        print("hello")
# class bus(Vechile):
#
#     def m1(self):
#         return "bus"
#
# class car(Vechile):
#     def m1(self):
#         return "car"


b=Vechile()
print(b.m1())

class Test:
    def move_zeros(self,list):
        newlist=[]
        count=0
        n=len(list)
        for i in range(0,len(list)):
            if list[i] != 0:
                newlist.append(list[i])
                count+=1
        print("non Zero elemnts:",count)
        print("zero elements:",len(list)-count)
        nz=len(newlist)

        for i in range(0,nz):
            list[i]=newlist[i]
            #print(list[i])
        for i in range(nz,len(list)):
            list[i]=0
            #print(list[i])
        print(list)








t=Test()
list=[0,1,0,1,0,1,0,0,0,0,0,1,110,20,0,30,40,50,0,70,0,99,88,0,240,250]
t.move_zeros(list)

class linear_ser:
    def serach_(self,list,target):
        n=len(list)
        for i in range(0,n):
            if list[i]==target:
                return  i,list[i]
        else:
            return "element not found"

list=[0,1,0,1,0,1,0,0,0,0,0,1,110,20,0,30,40,50,0,70,0,99,88,0,240,250]
target=99
s=linear_ser()
n=s.serach_(list,target)
a,b=n
print("the index at which lement found is:\t{} \ntarget element is:\t{}".format(a,b))