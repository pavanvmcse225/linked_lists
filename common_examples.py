from operator import index

#list = [10,20,30,40]
class Tes:
    def list_sum(self,list):
        sum = 0
        for ele in list:
            pos=list.index(ele)+1
            print("The {} element in the list:{}".format(pos,ele),end="\t\t\n")
            sum = ele + sum
        return sum
list = [10,20,30,40]
res=Tes()
s=res.list_sum(list)
print("The total sum of all the list elements is {}".format(s))

class large:
    def move_array(self,list):
        print("the original list is:",list)
        list.sort()
        print(list)
        print("the fir element shifted from last position to first:",list[-1:])
        print("the other elements:",list[:-1])
        l=list[-1:]+list[:-1]
        print(" the moved list is:",l)
        l.sort()
        print(l)



array=[900,10,20,30,40,70,90,100,200,500]
l=large()
l.move_array(array)