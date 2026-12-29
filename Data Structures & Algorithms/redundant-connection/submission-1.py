class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        # Nodes are 1-indexed (1 to n), so create an array of size n + 1
        parent = [i for i in range(n + 1)]
        rank = [1] * (n + 1)

        def find(node: int) -> int:
            # Find the root leader of the group (with path compression)
            if parent[node] != node:
                parent[node] = find(parent[node])
            return parent[node]

        def union(n1: int, n2: int) -> bool:
            root1, root2 = find(n1), find(n2)

            # Already in the same connected component -> adding this edge creates a cycle!
            if root1 == root2:
                return False

            # Merge the smaller group under the larger group
            if rank[root1] >= rank[root2]:
                parent[root2] = root1
                rank[root1] += rank[root2]
            else:
                parent[root1] = root2
                rank[root2] += rank[root1]

            return True

        for u, v in edges:
            if not union(u, v):
                return [u, v]

        return []