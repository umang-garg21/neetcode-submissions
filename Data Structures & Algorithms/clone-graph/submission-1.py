"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if node is None:
            return None

        if node.neighbors is None:
            return [[]]

        oldtonew= {}

        def rec_dfs(node):
            if node in oldtonew: # already cloned
                return oldtonew[node]
            
            print("Here")
            newnode= Node(node.val, [])
            oldtonew[node]= newnode

            for nb in node.neighbors:
                nb_clone = rec_dfs(nb)
                newnode.neighbors.append(nb_clone)

            return newnode

        rec_dfs(node)
        return oldtonew[node]
