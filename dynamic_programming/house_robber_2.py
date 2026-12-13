def rob( nums: list[int]) -> int:

    def rob_linear(houses: list[int]) -> int:
        prev2 = 0
        prev1 = 0

        for money in houses:
            current = max(prev1, money + prev2)
            prev2 = prev1
            prev1 = current

        return prev1

    if len(nums) == 1:
        return nums[0]

    case1 = rob_linear(nums[:-1])  # Exclude last
    case2 = rob_linear(nums[1:])   # Exclude first

    return max(case1, case2)

print(rob([1,2,3,1]))