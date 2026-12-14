class Solution(object):
    def countPyramids(self, grid):
        def count(mat):
            m, n = len(mat), len(mat[0])
            memo = {}
            
            def dfs(r, c):
                if r == m or c < 0 or c == n or mat[r][c] == 0:
                    return 0
                if (r, c) not in memo:
                    memo[(r, c)] = 1 + min(dfs(r + 1, c - 1), dfs(r + 1, c), dfs(r + 1, c + 1))
                return memo[(r, c)]
                
            total = 0
            for r in range(m - 1):
                for c in range(1, n - 1):
                    if mat[r][c] == 1:
                        total += dfs(r, c) - 1
            return total
            
        return count(grid) + count(grid[::-1])