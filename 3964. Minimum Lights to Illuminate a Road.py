class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n+1)

        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n-1, i + lights[i])

                diff[l] += 1
                diff[r+1] -= 1

        covered = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                covered[i] = True

        ans = 0
        i = 0

        while(i<n):
            if(covered[i]):
                i += 1
            else:
                ans += 1
                i +=3
        return ans            