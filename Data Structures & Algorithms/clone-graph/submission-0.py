"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return None
        
        old_to_new = {}
        
        def dfs(curr):
            #if we already cloned this node, return the clone immediately 
            if curr in old_to_new:
                return old_to_new[curr]
        
            #Create the clone and store it before recursing(handles cycles)
            copy = Node(curr.val)
            old_to_new[curr] = copy 

            #Recursively clone all neighbors and attach them
            for neighbor in curr.neighbors:
                copy.neighbors.append(dfs(neighbor))
            
            return copy

        return dfs(node)