
def rearrange(nums):
    n=len(nums)
    pos=[]
    neg=[]
    for i in range(0,n):
        if nums[i]>0:
            pos.append(nums[i])
        else:
            neg.append(nums[i])
        
    for i in range(0,len(pos)):
        nums[2*i]=pos[i]
        nums[(2*i)+1]=neg[i]
    return nums


nums=[-1,1]
print(rearrange(nums))



# Optimal O(n) time and O(1)/O(n) space solution
def rearrange(nums):
    n=len(nums)
    pos=0
    neg=1
    res=[0]*n
    for i in range(0,n):
        if nums[i]>0:
            res[pos]=nums[i]
            pos+=2
        else:
            res[neg]=nums[i]
            neg+=2
    return nums

nums=[-1,1]
print(rearrange(nums))