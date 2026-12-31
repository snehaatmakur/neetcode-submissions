class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # 1. Build the adjacency list
        adjacency = {i: [] for i in range(1, n + 1)}
        for u, v, w in times:
            adjacency[u].append((v, w))

        # 2. Min-heap stores tuples of (time_to_reach_node, node)
        min_heap = [(0, k)]
        visited = set()
        max_time = 0

        # 3. Process nodes in order of shortest travel time
        while min_heap:
            time, node = heapq.heappop(min_heap)

            # Skip if we already found the shortest path to this node
            if node in visited:
                continue

            visited.add(node)
            # Since we pop in increasing order of time, this updates to the slowest node
            max_time = max(max_time, time)

            # Push all unvisited neighbors into the heap
            for neighbor, weight in adjacency[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (time + weight, neighbor))

        # 4. If we visited all n nodes, return max_time; otherwise, some nodes are unreachable
        return max_time if len(visited) == n else -1