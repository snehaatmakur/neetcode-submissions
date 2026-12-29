class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adjacency = {}
        visited = set()

        for i in range(n):
            adjacency[i] = []
        
        for n1, n2 in edges:
            adjacency[n1].append(n2)
            adjacency[n2].append(n1)


        def dfs(curr, prev):
            if curr in visited:
                return False
            visited.add(curr)

            for neighbor in adjacency[curr]:
                if neighbor == prev:
                    continue
                if not dfs(neighbor, curr):
                    return False

            return True
        
        return dfs(0, -1) and len(visited) == n
