def Two_sum(nums):
    target = 13
    n = len(nums)
    hash_map={}
    for i in range(0,n):
        remaining = target - nums[i]
        if remaining in hash_map:
            return[hash_map[remaining],i]
        
        hash_map[nums[i]] =i

nums=[5,9,1,2,4,15,6,3]
print(Two_sum(nums))