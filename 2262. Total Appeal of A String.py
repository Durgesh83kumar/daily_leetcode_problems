class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        last = [-1] * 26
        total_appeal = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            total_appeal += (i - last[idx]) * (n - i)
            last[idx] = i

        return total_appeal