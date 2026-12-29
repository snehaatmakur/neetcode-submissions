class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjacency = {}
        in_degree = [0] * numCourses
        course_queue = deque()
        order = []

        for prereq in prerequisites:
            if prereq[0] not in adjacency:
                adjacency[prereq[0]] = []
            if prereq[1] not in adjacency:
                adjacency[prereq[1]] = [prereq[0]]
            else:
                adjacency[prereq[1]].append(prereq[0])
            in_degree[prereq[0]] += 1
        
        for i, val in enumerate(in_degree):
            if val == 0:
                course_queue.append(i)
        
        while course_queue:
            curr = course_queue.popleft()
            order.append(curr)

            for neighbor in adjacency.get(curr, []):
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    course_queue.append(neighbor)
        
        return order if len(order) == numCourses else []