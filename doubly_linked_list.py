
from fissix.pytree import Node

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):

        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur=self.head
            while cur.next!= None:
                cur=cur.next
            cur.next=new_node

    def traverse(self):
        if self.head == None:
            print("Singly Linked List is Empty, if you want to add data, you can add data using append method")
        else:
            cur=self.head
            while cur!=None:
                print(cur.data,end=" -> ")
                cur=cur.next
            print("None")

    def insert_at(self, data,position):
        new_node = Node(data)
        if position==0:
            new_node.next=self.head
            self.head=new_node
        else:
                count=0
                prev_node=None
                cur=self.head
                while cur.next!=None and count<position:
                    prev_node=cur
                    cur=cur.next
                    count+=1
                prev_node.next=new_node
                new_node.next=cur


    def delete(self,data):
        temp=self.head
        if temp.data==data and temp.next!=None:
            self.head=temp.next
            #del temp
            return
        else:
            found=False
            prev=None
            while temp!=None:
                if temp.data==data:
                    found=True
                    break
                else:
                    prev=temp
                    temp=temp.next
            if found:
                prev.next=temp.next
                #del temp
            else:
                print("Value not found")





sll=SinglyLinkedList()
sll.traverse()
#sll.append(1)
# sll.append(2)
# sll.append(3)
# sll.append(4)
li=[1,2,3,4,5,"hello","sai","ram",'$',1234]
for i in range(len(li)):
    sll.append(li[i])
sll.traverse()
sll.insert_at(99,1)
sll.insert_at(189,8)
sll.traverse()
sll.delete(99)
sll.traverse()
sll.delete(189)
sll.traverse()

def max(li):
    hash_map={}
    n=len(li)
    for i in range(n):
        hash_map[li[i]]=hash_map.get(li[i],0)+1
    return hash_map

l=[8,8,1,1,1,8,8,8,2,2,1,1,1,8,8,8,8]
s=max(l)
print(s)

max_count=0
max_element=None
for key,value in s.items():
    if key > max_count:
        max_count=value
        max_element=key
print(f"Element {max_element} with max_count is {max_count}")