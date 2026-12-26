class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        lst = []
        for i in range(len(bulbs)):
            if bulbs[i] not in lst:
                lst.append(bulbs[i])
            else:
                lst.remove(bulbs[i])
        
        return sorted(lst)