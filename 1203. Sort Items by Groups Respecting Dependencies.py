from collections import deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        
        group_graph = [[] for _ in range(group_id)]
        group_indegree = [0] * group_id
        
        group_items = [[] for _ in range(group_id)]
        for i in range(n):
            group_items[group[i]].append(i)

        for curr in range(n):
            for prev in beforeItems[curr]:
                if group[prev] == group[curr]:
                    item_graph[prev].append(curr)
                    item_indegree[curr] += 1
                else:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        def topo_sort(nodes, graph, indegree):
            queue = deque([node for node in nodes if indegree[node] == 0])
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == len(nodes) else []

        sorted_groups = topo_sort(range(group_id), group_graph, group_indegree)
        if not sorted_groups:
            return []

        ans = []
        for g in sorted_groups:
            sorted_items = topo_sort(group_items[g], item_graph, item_indegree)
            if len(sorted_items) != len(group_items[g]):
                return []
            ans.extend(sorted_items)

        return ans