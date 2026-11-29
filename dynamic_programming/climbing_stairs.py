def climbStairs( n: int) -> int:
    # looks like fibonacci problem
    memo = {}

    def f(k):
        if k <= 1:
            return 1
        if k in memo:
            return memo[k]
        memo[k] = f(k - 1) + f(k - 2)
        return memo[k]

    return f(n)



def climbStairs( n: int) -> int:
    if n <= 1:
        return 1
    # The array is a table of answers to smaller versions of the same problem
    dp = [0] * (n + 1) 
    dp[0], dp[1] = 1, 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]