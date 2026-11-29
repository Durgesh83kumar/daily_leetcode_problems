class UnionFind(object):
    def __init__(self, n):
        self.parent = range(n)
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1


class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        uf = UnionFind(n)
        ans = []

        for u, v in requests:
            pu, pv = uf.find(u), uf.find(v)
            if pu == pv:
                ans.append(True)
                continue

            allowed = True
            for x, y in restrictions:
                px, py = uf.find(x), uf.find(y)
                if (pu == px and pv == py) or (pu == py and pv == px):
                    allowed = False
                    break

            ans.append(allowed)
            if allowed:
                uf.union(pu, pv)

        return ans