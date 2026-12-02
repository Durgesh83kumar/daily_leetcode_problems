from collections import defaultdict

class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        for a, b in pairs:
            parent[find(a)] = find(b)
            
        components = defaultdict(list)
        for i, char in enumerate(s):
            components[find(i)].append(char)
            
        for root in components:
            components[root].sort(reverse=True)
            
        return "".join(components[find(i)].pop() for i in range(n))