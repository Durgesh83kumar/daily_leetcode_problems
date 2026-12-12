class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mx1 = 0
        mx2 = 0
        
        for x in nums:
            val = abs(x)
            if val > mx1:
                mx2 = mx1
                mx1 = val
            elif val > mx2:
                mx2 = val
                
        return mx1 * mx2 * 100000