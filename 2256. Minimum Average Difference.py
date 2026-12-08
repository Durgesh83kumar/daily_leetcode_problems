class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        
        min_diff = float('inf')
        min_index = 0
        
        for i, num in enumerate(nums):
            prefix_sum += num
            suffix_sum = total_sum - prefix_sum
            
            left_avg = prefix_sum // (i + 1)
            right_avg = 0 if i == n - 1 else suffix_sum // (n - i - 1)
            
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                min_index = i
                
        return min_index