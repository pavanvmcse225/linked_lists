from fissix.pytree import Node

class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

class SinglyLinkedList:
    def __init__(self):
        self.head=None

    def append(self,value):
        new_node = Node(value)
        if self.head is None :
            self.head=new_node
        else:
            cur=self.head
            while cur.next != None:
                cur=cur.next
            cur.next=new_node

    def traverse(self):
        if self.head == None:
            print("SLL is Empty List")
        else:
            cur=self.head
            while cur!=None:
                print(cur.value,end="-> ")
                cur=cur.next
            print("None")

    def insert(self,value,position):
        new_node = Node(value)
        #position=0
        if position==0:
            new_node.next=self.head
            self.head=new_node
        else:
            cur=self.head
            prev_node=None
            counter=0
            while cur != None and counter < position:
                prev_node=cur
                cur=cur.next
                #cur.next=new_node
                counter+=1
            prev_node.next = new_node
            new_node.next = cur


    def delete(self,value):
        temp = self.head
        if temp.next is not None:
            if temp.value==value:
                self.head=temp.next
                return
            else:
                found=False
                prev_node=None
                while temp!=None:
                    if temp.value==value:
                        found=True
                        break
                    prev_node=temp
                    temp=temp.next
                if found==True:
                    prev_node.next=temp.next
                    return
                else:
                    print("node Not Found")


    def get_length1(self):
        cur=self.head
        counter=0

        while cur is not None:
            counter+=1
            cur=cur.next
        return f"the length of the Singly Linked List is :{counter}"







sll=SinglyLinkedList()
sll.append(24)
sll.append(27)
sll.append(90)
sll.append("hello")
sll.append("world")
sll.append("Pavan")
sll.insert("Pavan",0)
sll.insert("nisha",5)
sll.insert("punda",6)
sll.insert("anusha",7)
sll.insert("koragu",9)
sll.traverse()
sll.delete("anusha")
sll.traverse()
sll.delete("punda")
sll.traverse()
sll1=SinglyLinkedList()
sll_length=sll.get_length1()
print(sll_length)
#for i in range(len()):
##sll.traverse()
#print(sll.head.value)
#print(sll.head.next.value)




