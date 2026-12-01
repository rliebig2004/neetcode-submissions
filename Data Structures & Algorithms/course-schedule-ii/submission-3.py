#DFS Solution

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        indegree = [0] * numCourses
        adj = [[] for i in range(numCourses)]

        for crs, pre in prerequisites:
            indegree[pre] += 1
            adj[crs].append(pre)

        q = deque()
        for n in range(numCourses):
            if indegree[n] == 0:
                q.append(n)

        res = []
        while q:
            node = q.popleft()
            res.append(node)
            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        
        res.reverse()
        return res if len(res) == numCourses else []