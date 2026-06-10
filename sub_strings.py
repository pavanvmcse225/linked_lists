#from lib2to3.pytree import Node
from fissix.pytree import Node
s="hello world"
print(s)

sub=[]
for i in range(0,len(s)):
    for j in range(1,len(s)+1):
        sub.append(s[i:j])
print(sub)

class subsrt:
    def show_subsrt(self,string):
        sub=[]
        for i in range(0,len(string)):
            for j in range(0,len(string)+1):
                #print(string[i:j])
                sub.append(string[i:j])
        return sub

s=subsrt()
l=s.show_subsrt("hello world")
print(l)

for i in range(1,5):
    for j in range(1,5+1-i):
        print("*",end="")
    print()

class rep:
    def  __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno

    def __str__(self):
        return f"{self.name} {self.rollno}"

s1=rep("durga",1)
s2=rep("raj",91)
print(s1)
print(s2)


def string_swap(s):
    return s[::-1]
print(string_swap("hello world"))

def string_swap2(s):
    n=len(s)
    left,right=0,n-1
    s=list(s)
    while left<right:
        if s[left]!=s[right]:
            s[left],s[right]=s[right],s[left]
            left+=1
            right-=1
    return "".join(s)

s="my world is pavan"
m=string_swap2(s)
print("the reversed string is:",m)
s=("my world is pavan and his words")
s=s[::-1]
print(s)

for i in range(-1,len(s)):
    print(s[i])

#s"".join(s.split())
print("the revers is:",s)


list8=[10,20,0,20,0,0,30,20,24,58,0]

def move_zero(num):
    list9=[]
    list7=[]
    for i in range(0,len(num)):
        if num[i]!=0:
            list9.insert(i,num[i])
            print(list9)
        else:
            list7.append(num[i])
            print(list7)
    return list9+list7


list8=[10,20,0,20,0,0,30,20,24,58,0]
S=move_zero(list8)
print(S)


def reversed(s):
    l=s.split(" ")
    print(type(l))
    print(l)
    i=0
    l1=[]
    while i<len(l):
        l1.append(l[i][::-1])
        i+=1
        print(l1)

    return " ".join(l1)

s=reversed("hello world how going life")
print("reveresed version is:",s)


def longest_odd(num):
    odd=[]
    n=len(num)
    for i in range(n-1,-1,-1):
        print(i)
        print(num[i])
        if int(num[i])%2!=0:
            return (num[0:i+1])
    return ""

s=longest_odd("24781696")
print(s)


class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

node1=Node(1)
node2=Node(5)
node3=Node(8)
node4=Node(10)

node1.next=node2
node2.next=node3
node3.next=node4


print(node1.next.next.value)





