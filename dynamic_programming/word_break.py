def wordBreak(self, s: str, wordDict: list[str]) -> bool:
    words = set(wordDict) # O(1) lookups
    n = len(s)
    dp = [False] * (n + 1) # make true where the matching word index is found
    dp[0] = True

    for i in range(1, n+1):
      for j in range(i):
        # check if the previous index is true and the current word is in the dictionary
        # if both are true, then set the current index to true
        if dp[j] and s[j:i] in words:
          dp[i] = True
          break # no need to check further j, because we found the matching word
    return dp[n]