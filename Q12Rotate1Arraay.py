nums=[1,2,3,4,5]
n=len(nums)
nums[:]=[nums[n-1]]+nums[0:n-1]
print(nums)

# using for loop
nums=[1,2,3,4,5]
n=len(nums)
temp=nums[n-1]
for i in range(n-2,-1,-1):
    nums[i+1]=nums[i]
nums[0]=temp
print(nums)