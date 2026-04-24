def Second_largest(nums):
    largest=float("-inf")
    second=float("-inf")
    n=len(nums)
    for i in range(0,n):
        if nums[i]>largest:
            largest=nums[i]
    for i in range(0,n):
        if nums[i]!=largest and nums[i]>second:
            second=nums[i]
    return second

nums=[55,32,97,-55,-45,45,32,88,21]
print(Second_largest(nums))     

# optimal solution with O(N) and Sc O(1)
def second_largest(nums):
    largest=float("-inf")
    second=float("-inf")
    n=len(nums)
    for i in range(0,n):
        if nums[i]>largest:
            second=largest
            largest=nums[i]
        elif nums[i]<largest and nums[i]>second:
            second=nums[i]

    return second

nums=[55,32,97,-55,-45,45,32,88,21]
print(Second_largest(nums))   
# TC->O(n),SC->O(1)