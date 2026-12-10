def combinationSum( candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()
    result = []
    selected = []

    def backtrack(start, remaining):
      if remaining == 0:
        result.append(selected.copy())  # copy, since selected keeps changing
        return

      for i in range(start, len(candidates)):
        num = candidates[i]
        if num > remaining:
            break                   # the rest are even larger

        selected.append(num)            # choose the current number
        backtrack(i, remaining - num)   # explore (i allows reuse)
        selected.pop()                  # undo the last choice

    backtrack(0, target)
    return result