class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        d = {}
        for i in range(len(arr)):
            if arr[i] not in d:
                d[arr[i]] = 1
            else:
                d[arr[i]] += 1
        
        for i in range(len(arr)):
            if d[arr[i]]==1:
                k -= 1
                if k==0:
                    return arr[i]
        else:
            return ""