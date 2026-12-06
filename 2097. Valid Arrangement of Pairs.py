from collections import defaultdict


class Solution(object):

  def validArrangement(self, pairs):
    graph = defaultdict(list)
    degree = defaultdict(int)

    for u, v in pairs:
      graph[u].append(v)
      degree[u] += 1
      degree[v] -= 1

    start_node = pairs[0][0]
    for node, diff in degree.items():
      if diff == 1:
        start_node = node
        break

    stack = [start_node]
    path = []

    while stack:
      curr = stack[-1]
      if graph[curr]:
        next_node = graph[curr].pop()
        stack.append(next_node)
      else:
        path.append(stack.pop())

    path.reverse()

    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]