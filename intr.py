from ctypes.wintypes import tagMSG


class Test:
    count=0
    def __init__(self):
        Test.count=Test.count+1
    @classmethod
    def no_of_objects(cls):
        print("Test class no_of_objects created:",Test.count)
t=Test()
t1=Test()
t2=Test()
t.no_of_objects()


class  Duck:
    def talk(self):
        print("Duck talking")
class Dog():
    def bark(self):
        print("Dog barking")
def f1(obj):
    if hasattr(obj,"bark"):
        obj.bark()
    elif hasattr(obj,"talk"):
        obj.talk()

d=Duck()
f1(d)
d=Dog()
f1(d)


a = [76, 23, 45, 12, 54, 9]
n = len(a)

for i in range(n):
    for j in range(0, n - i - 1):
        if a[j] > a[j + 1]:  # Descending
            a[j], a[j + 1] = a[j + 1], a[j]

print(a)


s="abcde"
target="deabc"

def check_avail(s,taget):
    if len(s)!=len(target):
        return False
    doube_S=s+s

    if target in doube_S:
        return f"string {s} is in {target}"
    else:
        return f"string {s} is not in target {target}"

s="abcde"
target="deabe"
n=check_avail(s,target)
print(n)


set1={1, 1, 1, 1, 110, 20, 30, 40, 50, 70, 99, 88, 240, 250, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
set2={0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0}
print(set1-set2)


list=[[10,2],[8,7],[1,6,0]]
flat_list=(sum(list,[]))
print(flat_list)

def merge_sub_list(list):
    new_list=[]
    for sublist in list:
        for item in sublist:
            new_list.append(item)
#print(new_list)
    return f"the merged list is: {new_list}"
list=[[10,2],[8,7],[1,6,0],[50,60,90,100]]
print(merge_sub_list(list))

emp={"ram":50,
     "som":60,
     "arun":13,
     "jalaj":80,
     "niru":25}

new_emp={}
for key,value in emp.items():
    if value < 30:
        new_emp[key]=value
print(new_emp)



a={'a':30,
   "b":40}
b={'b':50,
   "c":60,
   "d":70}

new_dat={}

for key,value in a.items():
    new_dat[key]=value
for key,value in b.items():
    new_dat[key]=value

print("the merged dictionary items are:",new_dat)

tup=((10,30),(60,80,70),(99,88,66))
tup1=sum(tup,())
print("the original tuple is:",tup)
print("the unpacked tuple is:",tup1)

def digit_count(n):
    count = 0

    while n > 0:
        count += 1
        n = n // 10

    return f"the digits in the numbers count : {count}"


result = digit_count(587389765)
print(result)


def palindrome(n):
    num=n
    result=0
    while n>0:
        ld=n%10
        result=result*10+ld
        n=n//10
    return f" Is the given number is palindrome :{num==result}"

pal=palindrome(505)
print(pal)

num1=678
print(num1%10)
print(num1//10)

def sum_of_digits(n):
    num=n
    result=0
    while n>0:
        ld=n%10
        result=result+ld
        n=n//10
    return result

di=sum_of_digits(5855526)
print(di)



def factors_of_digit(num):
    result=[]
    half=num//2 + 1
    for i in range(1,half):
        if num%i==0:
            result.append(i)
    result.append(num)
    return f"factors of {num } are { result }"

factors=factors_of_digit(8)
print(factors)

def freq_nums(nums):
    hash_map={}
    n=len(nums)
    for i in range(0,n):
       #if nums[i]==0:
        hash_map[nums[i]]=hash_map.get(nums[i],0)+1

    return hash_map


nums=[1,1,9,9,8,100,200,20,100,200,100,1,1,1,1,88,81,1,8,8,8,9,9,9]

l=freq_nums(nums)
print(l)
for key,value in l.items():
    print(f"the occurences of {key}'s : {value}")

s="missisiippi"
l=freq_nums(s)
print(l)
n=sorted(l.items(),key=lambda x:x[1],reverse=True )
print(n)
print("==" * 50)
print("the sorted dict items listed below\n")
for key,value in n:


    print(f"the occurence's of {key}'s : {value}")
print("=="*50)
for key,value in l.items():
    print(f"the occurences of {key}'s : {value}")


def sort_list(list):
    new_list=[]
    n=len(list)
    for i in range(0,n):
        for j in range(0,n-i-1):
            if list[j]>list[j+1]:
                list[j],list[j+1]=list[j],list[j+1]
    return list

m=[79,10,88,100]
li=sort_list(m)
print(li)



list1=[10,99,78,200,899,1,20]
n=sorted(list1,reverse=True)

print(l)
print(n)

def find_min(list):
    min=list[0]
    n=len(list)
    print("the original list is:",list)
    for i in range(0,n):
        if list[i]<min:
            min=list[i]
    return f"the min number in the list is {min}"

list=[10,88,99,20,30]
min=find_min(list)
print(min)

def find_rev(list):
    n=len(list)
    rev=[]
    print("the original list is:",list)
    for i in range(0,n):
        rev=[list[i]]+rev

        # for j in range(0,n-i-1):
        #     if list[j]>list[j+1]:
        #         list[j],list[j+1]=list[j+1],list[j]
    return f"the reversed list is {rev}"

list=[10,88,99,20,30]
rev=find_rev(list)
print(rev)
list1=['a','b','c','d','e','f']
rev1=find_rev(list1)
print(rev1)

def find_rev1(list):
    n=len(list)
    rev=[]
    print("the original list is:",list)
    for i in range(0,n):
        if list[i] not in rev:
            rev.append(list[i])
            ##print(rev)
    return f"the reversed list is {rev}"

list1=['a','b','c','d','e','f','a']
rev1=find_rev(list1)
print(rev1)
list2=[10,20,800,1,3,8,100,500,100]
rev2=find_rev(list2)
print(rev2)
list3=[10,20,10,0,0,20,10,10,200]
rev2=find_rev(list3)
print(rev2)




def rem_duplicates(list):
    n=len(list)
    new_list=[]
    for item in list:
        if item not in new_list:
            new_list.append(item)
    return new_list

list3=[10,20,10,0,0,20,10,10,200]
rem_list3=rem_duplicates(list3)
print(rem_list3)


def selection_sort(list):
    n=len(list)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if list[j] > list[min_index]:
                min_index=j
        list[i],list[min_index]=list[min_index],list[i]
    return (list)

list4=[10,2,19,88,55,3,90,6,200]
print(selection_sort(list4))
##print(sel)

def selection_sort_desc(lst):
    n = len(lst)

    for i in range(n):
        max_index = i

        for j in range(i + 1, n):
            if lst[j] < lst[max_index]:
                max_index = j

        lst[i], lst[max_index] = lst[max_index], lst[i]

    return lst


nums = [64, 25, 12, 22, 11]
print(selection_sort_desc(nums))

def sum_of_unique(nums):
    n=len(nums)
    uni_sum=0
    unique=[]
    for i in range(n):
        ##print("i",nums[i])
        #for j in range(i+1,n):
            ##print("j",nums[j])
            if nums[i] not in unique:
                uni_sum+=nums[i]
                unique.append(nums[i])
    return f"The sum of unique numbers is :{uni_sum} \nThe unique list is : {unique}"

nums=[10,20,30,10,20,10,10,40,50,10,10,90,100,90,90,90,100,90]
print(sum_of_unique(nums))

def count_1(nums,key):
    n=len(nums)
    count=0
    for i in range(n):
        if nums[i]==key:
            count+=1
    return f"No of 1's in the list is:{count}"

nums=[1,0,2,3,1,1,1,1,9,10,20,1,90,1,1,0,0,1,1,1,1,90,100,100,200,90,90,90,90]
print(count_1(nums,key=0))

def rotate_k_elements(nums,k):
    n=len(nums)
    list_new=[]
    list_new=nums[n-k:]+nums[:n-k]
    return (list_new)


nums=[10, 20, 30, 40, 50, 90, 100]
print("The original list:",nums)
n=rotate_k_elements(nums,3)
print(" the rotated list :",n)

print(nums[:3]) ## until 3 , positive gives from starting  , negative number gives from last
print(nums[3:])
print(nums[3:]+nums[:3])

def rotate_k_elements_br(nums,k):
    n=len(nums)
    rotations=k%n
    for i in range(0,k):
        e=nums.pop()
        print("the popped element is:",e)
        nums.insert(0,e)
        print(nums)
        ##print("the inserted element is:",nums.insert(0,e))
    return nums




nums=[10,90,30,40,9,2,4,5]
print("The original list:",nums)
#n=rotate_k_elements_br(nums,3)
print(" the rotated list :",rotate_k_elements_br(nums,2))

def move_zeroes(nums):
    n=len(nums)
    print("the original list:",nums)
    nums2=[]
    nums3=[]
    for i in range(n):
        if nums[i] != 0:
            #.remove(nums[i])
            nums2.append(nums[i])
    s=len(nums2)
    zeros=n-s
    print(zeros)
    for i in range(0,zeros):
        nums3.append(0)

    return nums2+nums3

list1=[0,10,0,0,0,20,0,40,0,9,0,2,4,5]
s=move_zeroes(list1)
print(s)


def find_occurences(nums,key):
    n=len(nums)
    nums2=[]
    nums3=[]
    for i in range(n):
        if nums[i] ==key:
            nums2.append(nums[i])
            nums3.append(i)

    return f"the number of {key } occurences {len(nums2)}\nthe list is :{nums2}\nthe indexes are :{nums3}\nthe upper bound index is :{nums3[-1]}\nthe lower bound index is :{nums3[0]} "

list3=[0,10,0,0,0,20,0,40,0,9,0,2,4,5]
s=find_occurences(list3,key=0)
print(s)


def move_zeros2(nums):
    n=len(nums)
    nums2=[]
    nums3=[]
    hash_map={}
    for i in range(n):
        if nums[i] != 0:
            nums2.append(nums[i])
        else:
            nums3.append(nums[i])
            hash_map[nums[i]]=i
            print(hash_map)
            for key,value in hash_map.items():
                print(f"the {key},present at index:{value}")
    return nums2+nums3
n=[0, 10, 0, 0, 0, 20, 0, 40, 0, 9, 0, 2, 4, 5]
l=move_zeros2(n)
print(l)
