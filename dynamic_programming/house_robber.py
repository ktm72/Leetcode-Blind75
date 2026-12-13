# def rob( nums: list[int]) -> int:
#     n = len(nums)
#     if n == 1:
#         return nums[0]

#     dp = [0] * n
#     dp[0] = nums[0]
#     dp[1] = max(nums[0], nums[1])

#     for i in range(2, n):
#         rob = nums[i] + dp[i - 2]
#         last_max_valid = dp[i - 1]
#         dp[i] = max(rob, last_max_valid) # taking either one

#     return dp[-1]

def rob(nums: list[int]) -> int:
    n = len(nums)
    if n == 1:
        return nums[0]
    
    prev2 = 0
    prev1 = 0
    for num in nums:
        curr = max(prev1, prev2 + num)
        prev2 = prev1
        prev1 = curr
    return prev1

print(rob([1,2,3,1]))
print(rob([2,7,9,3,1]))