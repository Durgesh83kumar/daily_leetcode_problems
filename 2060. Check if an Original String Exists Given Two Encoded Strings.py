class Solution(object):

  def possiblyEquals(self, s1, s2):
    n, m = len(s1), len(s2)
    memo = {}

    def dfs(i, j, diff):
      state = (i, j, diff)
      if state in memo:
        return memo[state]

      if i == n and j == m:
        return diff == 0

      if i < n and s1[i].isdigit() and diff <= 0:
        num = 0
        for k in range(i, min(i + 3, n)):
          if not s1[k].isdigit():
            break
          num = num * 10 + int(s1[k])
          if dfs(k + 1, j, diff + num):
            memo[state] = True
            return True
        memo[state] = False
        return False

      if j < m and s2[j].isdigit() and diff >= 0:
        num = 0
        for k in range(j, min(j + 3, m)):
          if not s2[k].isdigit():
            break
          num = num * 10 + int(s2[k])
          if dfs(i, k + 1, diff - num):
            memo[state] = True
            return True
        memo[state] = False
        return False

      res = False
      if diff == 0:
        if i < n and j < m and s1[i] == s2[j]:
          res = dfs(i + 1, j + 1, 0)
      elif diff > 0:
        if j < m and not s2[j].isdigit():
          res = dfs(i, j + 1, diff - 1)
      else:
        if i < n and not s1[i].isdigit():
          res = dfs(i + 1, j, diff + 1)

      memo[state] = res
      return res

    return dfs(0, 0, 0)