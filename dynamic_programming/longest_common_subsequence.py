def longestCommonSubsequence(self, text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    # n+1 makes column for each row, total row m+1
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # column inner loop, row outer loop
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                # i-1 -> prev row means move up
                # j-1 -> prev column means move left
                # i-1, j-1 -> prev diagonal means move up and left
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # compare the max of the previous row(cell above) and the previous column(cell left)
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]
    
print(longestCommonSubsequence("abcde", "ace"))