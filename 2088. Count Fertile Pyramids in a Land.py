class Solution(object):
    def countPyramids(self, grid):
        def count(mat):
            m, n = len(mat), len(mat[0])
            dp = list(mat[-1])
            total = 0
            
            for r in range(m - 2, -1, -1):
                new_dp = list(mat[r])
                for c in range(1, n - 1):
                    if mat[r][c] == 1:
                        new_dp[c] = 1 + min(dp[c - 1], dp[c], dp[c + 1])
                        total += new_dp[c] - 1
                dp = new_dp
                
            return total

        return count(grid) + count(grid[::-1])