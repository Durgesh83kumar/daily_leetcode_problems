class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ## Optimal approach

        n = len(nums)
        if n==0:
            return 0
        
        currentMax = nums[0]
        currentMin = nums[0]
        MaxProduct = nums[0]

        for i in range(1,n):
            current_value = nums[i]

            previous_max = currentMax
            previous_min = currentMin

            currentMax = max(
                current_value,
                previous_max * current_value,
                previous_min * current_value
            )

            currentMin = min(
                current_value,
                previous_max * current_value,
                previous_min * current_value
            )

            if currentMax>MaxProduct:
                MaxProduct = currentMax
            
        return MaxProduct


        ## Brute force approach

        # ans = max(nums)
        # n = len(nums)
        # for i in range(n-1):
        #     p = nums[i]
        #     for j in range(i+1, n):
        #         p *= nums[j]
        #         if p>ans:
        #             ans = p
        # return ans