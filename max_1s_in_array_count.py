####nums=[1,1,0,1,0,1,0,1,1,1,1,0,0,1,0,1,1,1,1,1,1]
def max_array(nums):
    count=0
    max_count=0
    for i in range(0,len(nums)):
        if nums[i] ==1:
            count+=1
        else:
            max_count=max(max_count,count)
            count=0
    return max(max_count,count)

nums=[0,1,0,1,0,1,1,1,1,1,1,1,1,1,0,0,0,1,0,1,1,1,1,1,1]
s=max_array(nums)
print("the maximum number of 0's occur's count is:",s)

