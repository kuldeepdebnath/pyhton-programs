def fun(nums):
    n=len(nums)
    largest=nums[0]
    for i in range(0,n):
        if nums[i] > largest:
            largest=nums[i]

    return largest



nums=[55,32,-97,0,12,67,-43,-89,21]
print(fun(nums))

# method 2

def fun(nums):
    n=len(nums)
    largest=float("-inf")
    for i in range(0,n):
        if nums[i] > largest:
            largest=nums[i]

    return largest



nums=[55,32,-97,0,12,67,-43,-89,21]
result=fun(nums)
print(result)