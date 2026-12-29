class Solution(object):
    def maxProfit(self, n, edges, score):
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)
            
        total_states = 1 << n
        dp = [-1] * total_states
        dp[0] = 0
        
        for mask in range(total_states):
            if dp[mask] == -1:
                continue
                
            pos = mask.bit_count() + 1 if hasattr(int, "bit_count") else bin(mask).count("1") + 1
            curr_profit = dp[mask]
            
            available = ~mask & (total_states - 1)
            while available:
                low_bit = available & -available
                i = low_bit.bit_length() - 1
                
                if (mask & prereq[i]) == prereq[i]:
                    next_mask = mask | low_bit
                    new_profit = curr_profit + score[i] * pos
                    if new_profit > dp[next_mask]:
                        dp[next_mask] = new_profit
                        
                available ^= low_bit
                
        return dp[total_states - 1]