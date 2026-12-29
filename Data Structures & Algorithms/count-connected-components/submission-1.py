class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjacency = {}
        visited = set()
        components = 0

        for i in range(n):
            adjacency[i] = []
        
        for n1, n2 in edges:
            adjacency[n1].append(n2)
            adjacency[n2].append(n1)

        def dfs(root):
            visited.add(root)
            for neighbor in adjacency[root]:
                if neighbor not in visited:
                    dfs(neighbor)

        for node in range(n):
            if node not in visited:
                dfs(node)
                components += 1
        
        return components