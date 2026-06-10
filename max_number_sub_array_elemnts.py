
#### find the largest combination of elements in the array.

def largest_elemnts_sub_array(num):
    sort = sorted(num)
    print (sort)
    lagrest=sort[-1]
    second_largest=sort[-2]
    sum=lagrest+second_largest

    return sum

li=[10,20,30,1,2,8,90,650,180,250,60]
re=largest_elemnts_sub_array(li)
print("the largest sum of sub arrays are:",re)
#sub_ele=re[0]+re[1]
#print(sub_ele)

