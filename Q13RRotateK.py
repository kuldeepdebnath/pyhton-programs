nums = [3, 9, 5, 6, 7, 2, 10, 9]
k = 3

def reverse(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

n = len(nums)
k %= n   # handle k > n

# step 1: reverse last k elements
reverse(nums, n - k, n - 1)

# step 2: reverse first n-k elements
reverse(nums, 0, n - k - 1)

# step 3: reverse whole array
reverse(nums, 0, n - 1)

print(nums)
