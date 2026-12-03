class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        seen = set() # keep track of nodes passed
        count = 0
        adj = {i:set() for i in range(n)} #preMapping

        # since it's undirected, we need to set the adjancency both directions -> using hashset prevents duplicates
        for a, b in edges:
            adj[a].add(b)
            adj[b].add(a)
        
        q = deque()

        # we evaluate each node and potential connections
        for i in range(n):
            if i not in seen:
                seen.add(i) #we will check this node and remove its connections
                count += 1
            if adj[i]:
                q.append(i) #we set as root and check its neighbors

            while q:
                q_len = len(q)
            
                for _ in range(q_len):
                    node = q.popleft()

                    while adj[node]:
                        nei = adj[node].pop()
                        seen.add(nei)
                        adj[nei].remove(node)

                        if adj[nei]:
                            q.append(nei)
            
        return count
                    