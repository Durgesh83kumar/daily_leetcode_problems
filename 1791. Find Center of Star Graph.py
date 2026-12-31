class Solution(object):
    def findCenter(self, edges):
        u, v = edges[0]
        if u in edges[1]:
            return u
        return v