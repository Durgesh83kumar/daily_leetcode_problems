from collections import deque

class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        S = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            S[i + 1] = S[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
        
        f = [0] * (n + 1)
        q = deque([0])
        
        for i in range(1, n + 1):
            slope = S[i] + k
            
            while len(q) >= 2:
                a, b = q[0], q[1]
                if f[b] - f[a] <= slope * (C[b] - C[a]):
                    q.popleft()
                else:
                    break
                    
            j = q[0]
            f[i] = S[i] * C[i] + k * C[n] + f[j] - slope * C[j]
            
            while len(q) >= 2:
                a, b = q[-2], q[-1]
                if (f[b] - f[a]) * (C[i] - C[b]) >= (f[i] - f[b]) * (C[b] - C[a]):
                    q.pop()
                else:
                    break
                    
            q.append(i)
            
        return f[n]