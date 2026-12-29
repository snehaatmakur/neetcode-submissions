class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = defaultdict(list)

        def can_reach(curr: int, target: int, visited: set) -> bool:
            if curr == target:
                return True
            visited.add(curr)

            for neighbor in graph[curr]:
                if neighbor not in visited:
                    if can_reach(neighbor, target, visited):
                        return True
            return False

        for u, v in edges:
            # If u can already reach v before adding [u, v], this edge creates the cycle
            if u in graph and v in graph and can_reach(u, v, set()):
                return [u, v]

            # Otherwise, safely add the undirected edge to the graph
            graph[u].append(v)
            graph[v].append(u)

        return []