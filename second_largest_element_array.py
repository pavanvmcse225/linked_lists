# program to print the second largest element in the array
def second_largest_element(nums):
    n=len(nums)
    # if n==1:
    #     return nums[0]
    for i in range(0,n):
        for j in range(i+1,n):
            if nums[i]>nums[j]:
                temp=nums[i]
                nums[i]=nums[j]
                nums[j]=temp
                # print (nums[i])
                # print (nums[j])
                #print(nums)
    return(nums[-2])
l=[1,8,9,6,5,7,10,900,11,1000,89,90,200,800]
s=second_largest_element(l)
print("second largest number",s)