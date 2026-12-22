class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        d = {}
        for i in range(len(s)):
            if s[i] not in d:
                d[s[i]] = 1
            else:
                d[s[i]] += 1
        
        if len(d) <= k:
            return 0
        
        freq = sorted(d.values())

        return sum(freq[:len(d)-k])