"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        # n = # num of nodes in the graph
        # node values = 1 - n 
        # idx[node] = node.val
        # input node starts at 1 (first idx)
        # start node1 -> copy = Node(node1.val)
        # for nei in node1.neighbors() -> copy of each neighbr and we append those copies to node1.neighbours

        # approach: dfs

        # base cases (hashmap):
        # need to check if curr node has been cloned
        # if it has -> return clone
        # otherwise -> nei in node1.neighbours will cal node1

        seen = {} # nodes that have been

        def dfs(node):

            if node in seen:
                return seen[node]
            
            copy = Node(node.val)
            seen[node] = copy
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))

            return copy

        return dfs(node) if node else None
        

        